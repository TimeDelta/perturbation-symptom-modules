# Presynaptic row corrections: what the sources support for the rows named by decision 9.122

Fable research pass, 21 December 2026, for condition (1) of the owner's ruling of 15 December 2026 on decision 9.122
("the named rows are corrected first, since admission is what makes a wrong row a label"). This record proposes the
corrections; it edits no CSV and makes no commit. Row numbers are 1-based data rows of
`docs/curated_presynaptic_receptors.csv` as it stands on `main` (95 data rows, header as row 0).

How it was read. Abstracts and bibliographic fields are from PubMed through the PubMed connector; full texts are from
PubMed Central through the connector's full-text tool or from pages read with `experiments/read_public_page.py`.
Saved copies are in `data/raw/public_pages/fable_2026-12-21_presynaptic_row_corrections/` with the SHA-256 of each in the
progress log. Every quotation below was checked word for word against its saved copy by
`presynaptic_row_corrections_2026-12-21/check_quotes.py`; where the saved copy writes a Greek letter or a subscript
differently from the quotation, the note beside it says so. No licence was verified by this pass (that runs on Opus);
licence statements met while reading are recorded in the last section. Nothing was measured on any graph.

A point of the table's design that every proposal below rests on. The loader's docstring
(`mechanistic_pathway_learning/graph/neurotransmission_regulation.py`) says: "Somatodendritic receptors act on firing
and terminal receptors on exocytosis; both end at release here, since the graph has one membrane potential for a
generic neuron, and the site is kept in the evidence." So a somatodendritic row's `effect_on_release` is the sign of
the receptor's effect on release by way of firing. The loader also needs a gene on every row (each row becomes an
activation node `RCPT_<gene>`), so a row that takes no gene can only be carried out as a row removed, unless the
loader is changed; that is an engineering choice for the session, noted where it arises.

## Group A. Row 18: HTR1A, serotonin on serotonergic neurons, somatodendritic autoreceptor

**What the row asserts now.** `HTR1A, serotonin, serotonergic, autoreceptor, somatodendritic, -1, "Gi/o, GIRK
activation", rodent, PMID 11821026, doi 10.1016/s0014-2999(01)01607-7`, with the quote "In conclusion, the loss of
control of the 5-HT1A autoreceptor in 5-HT1A-/- mice lead to a significant enhancement of 5-HT neuronal firing, but it
did not alter 5-HT or norepinephrine release in any of the brain structures examined."

**What the cited paper supports** (PMID 11821026, Richer, Hen and Blier 2002, Eur J Pharmacol; abstract only, no PMC
copy). Two different things, and only one is about this row:

- Firing: "The mean firing rate of 5-HT neurons was nearly doubled in 5-HT1A-/- mice, although 65% of the neurons were
  firing in their normal range." That is the sign the row needs for the firing step (receptor lost, firing up).
- Release: the release the paper measured was "the electrically evoked release of [3H]5-HT" from "preloaded brain
  slices", under 5-HT1B/1D and alpha2 agonists. A slice stimulated electrically does not depend on the cell's own
  firing, so this measurement does not test the somatodendritic route at all; the paper's "did not alter 5-HT ...
  release" is about the terminal autoreceptors' function in knockouts, not about 5-HT1A's own effect on release.

So the citation supports the sign on firing and says nothing in favour of the sign on release; quoted as the row
quotes it, it reads as a contradiction of the row. The row's sign is not wrong, but this is the wrong paper and the
wrong sentence for it.

**What other sources support.** A negative effect of 5-HT1A activation on serotonin release, by local application in
the raphe and with the receptor's identity shown genetically:

1. PMID 9863668 (Adell and Artigas 1998, Br J Pharmacol 125:1361-7, doi 10.1038/sj.bjp.0702206; PMC1565710), rat,
   microdialysis in the median raphe, agonist applied through the probe: "The perfusion of 1-100 microM of 8-OH-DPAT or
   the novel 5-HT1A agonist BAY x 3702 decreased the efflux of 5-HT, whereas the perfusion of the 5-HT1A antagonist
   WAY-100635 failed to alter 5-HT release." and "The decrease in dialysate 5-HT induced by 100 microM 8-OH-DPAT was
   reversed by the concurrent perfusion of 100 microM WAY-100635."
2. PMID 15009637 (Bortolozzi, Amargos-Bosch, Toth, Artigas and Adell 2004, J Neurochem 88:1373-9, doi
   10.1046/j.1471-4159.2003.02267.x), mouse, microdialysis in the dorsal raphe, knockout against wild type:
   "(R)-(+)-8-Hydroxy-2-(di-n-propylamino)tetralin hydrobromide (8-OH-DPAT, 0.5 mg/kg) reduced 5-HT levels to 30% of
   basal values in 5-HT1A+/+ mice, but not in 5-HT1A-/- mice." This is the one that names the gene's product by
   deleting it. Same laboratory as source 1 (Artigas and Adell), so the two are not independent groups.
3. PMID 11504806 (Knobelman, Hen, Blendy and Lucki 2001, J Pharmacol Exp Ther 298:1092-100; no DOI in the PubMed
   record), mouse, an independent group: "5-HT(1A) receptor knockout mice failed to demonstrate reduction of
   extracellular 5-HT in response to systemic administration of the 5-HT(1A) receptor agonist
   R-8-hydroxydipropylaminotetralin (R-8-OH-DPAT)".
4. PMID 11071365 (Bagdy, Kiraly and Harsing 2000, Neurochem Res 25:1465-73, doi 10.1023/a:1007672008297; already cited
   by row 84), rat midbrain raphe slices: "The 5-HT1A receptor agonist 8-OH-DPAT (0.01 to 1 microM) and the 5-HT1B
   receptor agonist CGS-12066A (0.01 to 1 microM) inhibited the electrically stimulated [3H]serotonin and [3H]GABA
   release." and "The 5-HT1A antagonist WAY-100135 (1 microM) was without effect on [3H]serotonin and [3H]GABA efflux
   by itself but it reversed the 8-OH-DPAT-induced transmitter release inhibition."
5. PMID 2466516 (Sharp, Bramwell and Grahame-Smith 1989, Br J Pharmacol 96:283-90, doi
   10.1111/j.1476-5381.1989.tb11815.x; PMC1854361), rat, systemic agonist, release measured in a projection field:
   "8-hydroxy-2-(di-n-propylamino)tetralin (8-OH-DPAT) caused a dose-dependent (5-250 micrograms kg-1, s.c.) reduction
   of 5-HT in hippocampal dialysates."

**Disagreements, recorded and not settled.**

- Tonic against phasic. The receptor lowers release when it is activated, but several sources find it is not active
  at rest. Source 1: "the basal release of 5-HT in the median raphe nucleus does not appear to be under the tonic
  control of somatodendritic 5-HT1A receptors by endogenous 5-HT. Instead, this feedback mechanism seems to be
  triggered when an excess of the transmitter or a 5-HT1A agonist is present in the extracellular space of the median
  raphe nucleus." Source 2: "Baseline 5-HT concentrations did not differ between both lines of mice, which is
  consistent with a lack of tonic control of 5-HT1A autoreceptors on DR 5-HT release." Against them, PMID 11299323
  (Parsons, Kerr and Tecott 2001, J Neurochem 77:607-17, doi 10.1046/j.1471-4159.2001.00254.x), a different group and
  a different knockout line, measured in projection fields: "Baseline dialysate serotonin levels were significantly
  elevated in mutant animals as compared with wild-types both in frontal cortex (mutant = 0.44 +/- 0.05 n M; wild-type
  = 0.28 +/- 0.03 n M) and hippocampus (mutant = 0.46 +/- 0.07 n M; wild-type = 0.27 +/- 0.04 n M)." All of these
  agree on the sign; they disagree on whether it shows at baseline. The sign is what the row carries.
- An earlier null from the laboratory of source 1. PMID 7682600 (Adell, Carceller and Artigas 1993, J Neurochem
  60:1673-81, doi 10.1111/j.1471-4159.1993.tb13390.x): "8-Hydroxy-2-(di-n-propylamino)tetralin (8-OH-DPAT), at 1 or 10
  microM, perfused into the raphe did not change the outputs of 5-HT or 5-HIAA." and it concluded that raphe 5-HT "is
  not dependent on either nerve impulse of 5-HT neurons or local activation of 5-HT1A receptors". The 1998 paper from
  the same laboratory reports the opposite for both points in the median raphe ("Tetrodotoxin (1 microM) and reserpine
  (5 mg kg(-1), i.p.) virtually suppressed the output of 5-HT"). The 1993 abstract still reports the systemic effect:
  "The systemic injection of 0.1 mg/kg 8-OH-DPAT decreased dialysate 5-HT and 5-HIAA in the raphe and hippocampus."
  Which of the two local results holds was not settled here beyond noting that the later paper and the knockout agree.

**Proposed correction.** Keep the row and its sign; replace its source and quote, because the present quote states
the opposite of what the row needs.

| field | now | proposed |
|---|---|---|
| effect_on_release | -1 | -1 (unchanged) |
| pmid | 11821026 | 15009637 |
| doi | 10.1016/s0014-2999(01)01607-7 | 10.1046/j.1471-4159.2003.02267.x |
| supporting_quote | "In conclusion, the loss of control ... any of the brain structures examined." | "(R)-(+)-8-Hydroxy-2-(di-n-propylamino)tetralin hydrobromide (8-OH-DPAT, 0.5 mg/kg) reduced 5-HT levels to 30% of basal values in 5-HT1A+/+ mice, but not in 5-HT1A-/- mice." |
| mechanism | Gi/o, GIRK activation | unchanged; not re-sourced by this pass (none of the abstracts read states the G protein or the channel) |

The second source to record beside the row is PMID 11504806 (independent group, same result in another knockout
study); PMID 9863668 is the local-application evidence that the site is the raphe. The stated restriction to record
with the row: the effect is on stimulated or agonist-driven release, and its presence at baseline is disputed (above).
PMID 11821026 can stay in the record as the firing evidence but should not be the row's citation.

What was not settled: the mechanism cell ("Gi/o, GIRK activation") rests on no source read here.

## Group B. Rows 28 and 89: HRH3, histamine on serotonergic and on GABAergic terminals

**What the rows assert now.** Row 28: `HRH3, histamine, serotonergic, heteroreceptor, presynaptic_terminal, -1, "Gi/o,
Cav2 inhibition", both, PMID 35447544, doi 10.1016/j.biopha.2022.112947`. Row 89: the same with `GABAergic`. Both carry
one quote from the abstract of a 2022 review (Abdulrazzaq, Bastaki and Adeghate, Biomed Pharmacother): "H3 receptors
are predominantly resident in the presynaptic region of neurons containing histamine, where they modulate the synthesis
and release of histamine (autoreceptor) or other neurotransmitters such as dopamine, norepinephrine, gamma-aminobutyric
acid (GABA), glutamate, acetylcholine and serotonin (all heteroreceptors)." (PubMed writes "gamma-aminobutyric acid" as
the Greek letter followed by "-aminobutyric acid".)

**What the cited review supports.** That the receptor is presynaptic and acts on the release of both transmitters. Its
verb is "modulate": no direction, no preparation, no species for either transmitter. It supports neither sign, and it
is a review, so it is not the measurement in any case. Only its abstract was read (no PMC copy).

### Row 28, serotonin: a sign is stated, by two independent groups

1. PMID 1965326 (Fink, Schlicker, Neise and Gothert 1990, Naunyn Schmiedebergs Arch Pharmacol 342:513-9, doi
   10.1007/BF00169038), rat cortex slices and synaptosomes: "The electrically (3 Hz) evoked tritium overflow from slices
   was inhibited by histamine and the H3 receptor agonists R-(-)-alpha-methylhistamine and N alpha-methylhistamine"; in
   synaptosomes, "histamine inhibited the overflow evoked by introduction of Ca2+"; and the conclusion, "The results
   provide evidence that exogenous and probably also endogenous histamine inhibits serotonin release in the rat brain
   cortex via presynaptic histamine H3 receptors." The synaptosome experiment is what puts the receptor on the
   serotonergic terminal itself. The antagonists alone raised release ("Given alone, impromidine, thioperamide and a
   low concentration of burimamide facilitated the electrically evoked overflow"), so the inhibition is tonic there.
   The same laboratory's first report is PMID 3412497 (Schlicker, Betz and Gothert 1988, doi 10.1007/BF00182737):
   "The results suggest that histamine inhibits serotonin release in the rat brain cortex via histamine H3 receptors,
   which may be located presynaptically."
2. PMID 15470136 (Threlfell, Cragg, Kallo, Turi, Coen and Greenfield 2004, J Neurosci 24:8704-10, doi
   10.1523/JNEUROSCI.2690-04.2004; PMC6729965), an independent group, rat midbrain slices, voltammetry in the
   substantia nigra pars reticulata: "Selective H3R agonists (R)-(-)-alpha-methyl-histamine or immepip inhibited evoked
   5-HT release by up to 60%. This inhibition was prevented by the H3R antagonist thioperamide but not by the 5-HT1B
   receptor antagonist isamoltane." and "H3R inhibition of 5-HT release prevailed in the presence of GABA or glutamate
   receptor antagonists (ionotropic and metabotropic), suggesting minimal involvement of GABA or glutamate synapses."

**Disagreement recorded.** PMID 22115898 (Aquino-Miranda, Osorio-Espinoza, Escamilla-Sanchez, Gonzalez-Pantoja, Ortiz
and Arias-Montano 2012, Neuropharmacology 62:1127-33, doi 10.1016/j.neuropharm.2011.11.004), rat olfactory bulb
slices: the H3 agonist RAMH "had no effect on the release of" labelled GABA, D-aspartate, dopamine "or" labelled 5-HT
"evoked by depolarization with high K(+) (20 or 40 mM)" (the abstract's sentence carries isotope markup that is not
reproduced here; it is in the saved record). So the effect is absent in at least one region; cortex and substantia
nigra show it.

**Proposed correction, row 28.** Keep the row and the sign; replace the source and the quote; narrow the species.

| field | now | proposed |
|---|---|---|
| effect_on_release | -1 | -1 (unchanged; now sourced) |
| species_evidence | both | rodent (both sources are rat; no human measurement was found or looked for beyond these) |
| pmid | 35447544 | 1965326 |
| doi | 10.1016/j.biopha.2022.112947 | 10.1007/BF00169038 |
| supporting_quote | the review's "modulate" sentence | "The results provide evidence that exogenous and probably also endogenous histamine inhibits serotonin release in the rat brain cortex via presynaptic histamine H3 receptors." |
| mechanism | Gi/o, Cav2 inhibition | not sourced by this pass for serotonergic terminals: neither abstract names a G protein or a calcium channel. Either leave it marked unsourced or shorten it to what a source states. |

Second, independent source beside the row: PMID 15470136. Stated restriction beside the row: no effect on 5-HT release
in olfactory bulb slices (PMID 22115898).

### Row 89, GABA: a sign is stated, and so is its absence in three regions

Sources that state inhibition of GABA release:

1. PMID 11483709 (Jang, Rhee, Watanabe, N. Akaike and A. Akaike 2001, J Physiol 534:791-803, doi
   10.1111/j.1469-7793.2001.00791.x; PMC2278729), rat ventromedial hypothalamic neurones with attached terminals: "In
   conclusion, histamine inhibits spontaneous GABA release from presynaptic nerve terminals projecting to VMH neurones
   by inhibiting presynaptic P/Q-type Ca(2+) channels via a G-protein coupled to H(3) receptors and this may modulate
   the excitability of VMH neurones." This one sentence carries the sign, the site and the row's mechanism (a P/Q-type
   channel is a Cav2 channel, Cav2.1; that equivalence is nomenclature and is not stated in the abstract). The G
   protein is not named as Gi/o in the abstract; what it says is "The GTP-binding protein inhibitor N-ethylmaleimide
   (10 microM) removed the histaminergic inhibition of GABAergic sIPSCs."
2. PMID 29170631 (Takei, Yamamoto, Bae, Shirakawa and Kobayashi 2017, Front Neural Circuits 11:85, doi
   10.3389/fncir.2017.00085; PMC5684127), an independent group, rat insular cortex, paired recordings and electron
   microscopy: "Miniature EPSC or IPSC recordings support the hypothesis that the activation of H_3_ receptors
   suppresses the release of glutamate and GABA from presynaptic terminals." and "The colocalization of H_3_ receptors
   and glutamate decarboxylase or vesicular glutamate transport protein 1 in presynaptic axon terminals was confirmed
   through double pre-embedding microscopy" (the underscores are the saved record's subscript marks).
3. PMID 11325806 (Arias-Montano, Floran, Garcia, Aceves and Young 2001, Br J Pharmacol 133:165-71, doi
   10.1038/sj.bjp.0704053; PMC1572768), rat striatal slices: "These observations demonstrate that histamine H(3)
   receptor activation strongly inhibits the dopamine D(1) receptor-dependent release of [(3)H]-GABA from rat striatum;
   primarily through an interaction at the terminals of GABA neurones." The same group in the substantia nigra pars
   reticulata, PMID 9252235 (Garcia, Floran, Arias-Montano, Young and Aceves 1997, Neuroscience 80:241-9, doi
   10.1016/s0306-4522(97)00100-0): "The histamine H3 receptor-selective agonist immepip (1 microM) and the
   non-selective agonist histamine (100 microM) inhibited [3H]GABA release by 78 +/- 2 and 80 +/- 2%, respectively."
   In both, the inhibited release is the component that depends on dopamine D1 receptor activation.

Sources that state no effect on GABA release, all from one laboratory (senior author Arias-Montano), which is also the
laboratory of source 3:

- Globus pallidus, slices: PMID 21195747 (Osorio-Espinoza et al. 2011, doi 10.1016/j.neuroscience.2010.12.051; row
  70's citation): the agonist immepip "had no effect on the release of" labelled GABA or dopamine "evoked by
  depolarization with high (20 mM) K(+), but significantly reduced" labelled D-aspartate release.
- Globus pallidus, synaptosomes: PMID 24884070 (Morales-Figueroa et al. 2014, ACS Chem Neurosci 5:637-45, doi
  10.1021/cn500001m; PMC4140591): "Perfusion of synaptosomes with the H3R agonist immepip (100 nM) had no effect on
  K(+)-evoked [(3)H]-GABA release, but inhibited the stimulatory action of A2AR activation." This is the second
  source row 9.122 describes as a replication and not an independent group; read whole, it is not a plain absence:
  the receptor is on the terminals ("The presence of presynaptic H3Rs was confirmed by the specific binding of" a labelled H3 ligand) and
  lowers GABA release whenever adenosine A2A receptors are raising it.
- Thalamus, synaptosomes: PMID 17027043 (Garduno-Torres, Trevino, Gutierrez and Arias-Montano 2007, Neuropharmacology
  52:527-35, doi 10.1016/j.neuropharm.2006.08.001): "Conversely, immepip (up to 1 microM) had no effect on
  depolarisation-evoked [(3)H]-GABA release."
- Olfactory bulb, slices: PMID 22115898 (above).

A further negative from a different group and method: PMID 9379777 (Yamamoto, Mochizuki, Okakura-Mochizuki, Uno and
Yamatodani 1997, Methods Find Exp Clin Pharmacol 19:289-98; no DOI in the PubMed record), microdialysis in the rat
anterior hypothalamus: "These results suggest that the effect of thioperamide on GABA release is not mediated by
histamine H3 receptors and that thioperamide acts on the transporter to cause an efflux of GABA from neurons and/or
glia." It bears on method as well: an increase of GABA under thioperamide is not by itself evidence of an H3 effect.

**How the disagreement reads.** No source read reports H3 raising GABA release. Where a sign is stated it is negative
(ventromedial hypothalamus, insular cortex, striatum, substantia nigra pars reticulata); where none is found the
region is the globus pallidus (unless A2A receptors are active), the thalamus, the olfactory bulb, or the anterior
hypothalamus in vivo. The negatives in the first three regions are one laboratory's; the positive results come from
three laboratories, one of them the same. This is a stated context, not a contradiction of sign, and it matches what
row 9.122 already records. The mechanism differs by terminal too: P/Q-type channels in the hypothalamus (source 1),
but at striato-pallidal terminals PMID 30565027 (Morales-Figueroa et al. 2019, Purinergic Signal 15:85-93, doi
10.1007/s11302-018-9638-z; PMC6439125) found "Neither A_2A_R activation nor H_3_R stimulation modified calcium entry
through voltage-gated calcium channels in GP synaptosomes" and placed the interaction "at the level of cAMP
formation".

**Proposed correction, row 89.** Keep the row and the sign; replace the source and the quote; narrow the species;
record the restriction.

| field | now | proposed |
|---|---|---|
| effect_on_release | -1 | -1 (unchanged; now sourced) |
| species_evidence | both | rodent (every source is rat) |
| pmid | 35447544 | 11483709 |
| doi | 10.1016/j.biopha.2022.112947 | 10.1111/j.1469-7793.2001.00791.x |
| supporting_quote | the review's "modulate" sentence | "In conclusion, histamine inhibits spontaneous GABA release from presynaptic nerve terminals projecting to VMH neurones by inhibiting presynaptic P/Q-type Ca(2+) channels via a G-protein coupled to H(3) receptors and this may modulate the excitability of VMH neurones." |
| mechanism | Gi/o, Cav2 inhibition | the calcium-channel half is now sourced for this terminal (P/Q-type); "Gi/o" is not stated in the abstract, which says only "a G-protein". Proposed wording: `G protein, P/Q-type (Cav2.1) channel inhibition (ventromedial hypothalamus); cAMP/PKA at striato-pallidal terminals`. |

Second, independent source beside the row: PMID 29170631. Restriction beside the row: no effect of the agonist alone
on GABA release in globus pallidus, thalamus and olfactory bulb (PMIDs 21195747, 24884070, 17027043, 22115898, one
laboratory); in striatum and substantia nigra the inhibited release is the D1-dependent component (PMIDs 11325806,
9252235). The table has no column for a restriction, so until it has one this lives in this record and in row 9.122.

What was not settled for Group B: whether any human tissue measurement exists for either transmitter (not searched,
so `rodent` is proposed and not `both`); the G protein class at either terminal (pertussis-toxin evidence was read
only for thalamic membranes in PMID 17027043, which is binding, not release); the serotonin row's calcium-channel
mechanism, for which no source was found among those read.

## Groups C and D: not completed (the pass stopped when its model changed)

This pass ran on Fable, as CLAUDE.md's "Models" section requires for research. After Group B was written and the
sources for Group C had been read, the session's model changed to Opus 5. The same section says a research step whose
model falls back from Fable "is stopped and reported, not finished on the fallback model", so the pass stopped at that
point. Groups A and B above were written on Fable and are complete. Group C (rows 8 to 11) has its source read and
summarised in step 5 of the progress log but is not written up; Group D (rows 21, 86, 95) was not started, and no
source for it was read. Both need a pass on Fable.

## Added by the session, 21 December 2026

The sources this pass saved were written under `docs/records/2026-12/presynaptic_row_corrections_2026-12-21/` and
were moved to `data/raw/public_pages/fable_2026-12-21_presynaptic_row_corrections/`, where third-party copies belong
and stay out of git (CLAUDE.md, "Reading sources"). The references above and `check_quotes.py` were rewritten to the
new path, and the check runs there: 60 quotations against 10 texts, 0 not found. The count was 59 before this
note was appended and is 60 with it, this note itself carrying a quotation the checker reads. Nothing else in
this record changed.

The pass stopped because the session's model fell back from Fable to Opus mid-run, which CLAUDE.md requires a research
step to stop and report rather than finish. Groups A and B were done on Fable and stand. Groups C and D are owed: the
Group C source is read and saved, with what it shows per gene in step 5 of the progress log, so that group is a
write-up rather than a fresh search; Group D was not started.

## Correction to the section above, 23 December 2026

Records here are append-only, so the two sections above are left exactly as they were written and are corrected
by this addition rather than by an edit. Group C is written above, by the Fable pass of 23
December 2026. Group D's sources were read on Fable on 21 December 2026, after this section was written, and are
quoted in step 11 of the progress log, so the sentence below that no source for it was read was true when written and
is not true now. What that leaves owed is Group D's write-up, not its reading. The last section of this record says
where each group stands.

## Group C, written 23 December 2026 and appended here

This section belongs with Groups A and B above, before the two closing sections, and is appended at the end
because a record is not rewritten. Read it as the third of the four groups.

## Group C. Rows 8 to 11: CHRNA4, CHRNA5, CHRNA6, CHRNB3, acetylcholine on dopaminergic terminals

How this section was made, which differs from Groups A and B. It was written by a Fable pass of 23 December 2026,
started by a session on another model, and it is a write-up of a source read on Fable on 21 December 2026, not a fresh
reading. The one source is the paper all four rows cite: PMID 22396410, Exley et al. 2012, J Neurosci, doi
10.1523/JNEUROSCI.4985-11.2012. Its full text was saved on 21 December as `exley2012_fulltext_from_pmc_page.txt`
under `data/raw/`, which is ignored by git, so the checkout this section was written in holds neither that saved copy
nor the quotation checker. Every quotation of the paper below is therefore copied character for character out of the
progress log (steps 7 and 13), where the passes that held the saved copy left them. The quotation check was last run,
and passed, on the machine that held the copy (step 14 of the log: 94 quotations from 2 documents against 18 texts, 0
pieces not found); this pass could not repeat it. Step 7's quotations spell the Greek letters out ("alpha6", "beta2")
where the saved copy has the letters themselves, and write the concentration unit and the subscript of [DA]o with the
saved copy's spacing ("30 n m", "[DA] o"); step 13's two carry the saved copy's own Greek letters. Both are
reproduced as the log has them.

**What the four rows assert now.** Each reads `<gene>, acetylcholine, dopaminergic, heteroreceptor,
presynaptic_terminal, 1, "ionotropic cation", rodent, PMID 22396410, doi 10.1523/JNEUROSCI.4985-11.2012`, and all four
carry one and the same supporting quote, the abstract's alpha5 sentence. The cell reads, copied from the CSV and not
checked by this pass against the saved copy: "We show that the nAChR subtypes that dominantly regulate dopamine
transmission depend critically upon alpha5 subunits in the dorsal CPu in alpha4alpha5(non-alpha6)beta2-nAChRs but not
in NAc core, where alpha4alpha6beta2beta3-nAChRs are required." Decision 9.122 names these rows under condition (1)
as "rows 8 to 11 (one quote carrying four mutually exclusive subregional restrictions)".

**Row 8, CHRNA4.**

- What the cited paper supports. A dependence of the nicotinic regulation of dopamine release on alpha4, in nucleus
  accumbens core: "These data suggest that the beta2* nAChRs regulating DA release in NAc core depend strongly on
  alpha6, alpha4, and beta3 subunits, but less so on alpha5 subunits" (Greek letters in the saved copy). In dorsal
  caudate-putamen the paper says the opposite of a simple dependence: "In dorsal CPu, we show that, in contrast to NAc
  core, no single type of subunit (of α4-α6, β3) is necessary to support nAChR regulation of DA release by
  ACh/nicotine.", and there the alpha4-mediated control itself depends on another subunit, "that alpha4 function
  critically requires alpha5".
- Proposed correction. Keep the row; replace its quote with the NAc core dependence sentence above, since the shared
  alpha5 sentence says nothing about this gene's own role. The sign `1` stands only with a subregion (NAc core) and a
  stimulation frequency attached; see the paragraph on all four rows.
- Limits. One source. For CPu the paper gives a necessity relation (alpha4 function requires alpha5), not a measured
  direction of release for alpha4, so the row is supported for NAc core and not shown for CPu.

**Row 9, CHRNA5.**

- What the cited paper supports. Not the row as it stands. For NAc core the paper states a negative: the regulation
  there depends "strongly on alpha6, alpha4, and beta3 subunits, but less so on alpha5 subunits", and "In alpha5 nulls
  by contrast, the frequency sensitivity of DA release in drug-free conditions followed a bell-shaped curve unlike the
  other null mice." The requirement it does establish for alpha5 is confined to dorsal CPu: "that alpha4 function
  critically requires alpha5", and "We reveal that α5 subunits are essential to α4* nAChR
  function in CPu but not in NAc core, regions respectively associated with instrumental and habitual behaviors versus
  pavlovian associations."
- Proposed correction. One of two, and the choice is the owner's. Either the row is restricted to dorsal CPu and
  carries one of the two CPu sentences just quoted in place of the shared quote, or the row is removed. It cannot stay
  as a general striatal `1`: for NAc core the paper's own finding is that the regulation depends less on alpha5
  than on the other three.
- **Ruled 23 December 2026, the owner: "Restrict row 9 to CPu".** So the row stays, restricted to dorsal CPu, and is
  not removed. Two things follow, and neither is settled by the ruling itself. **The quote**: the row carries a CPu
  sentence in place of the shared alpha5 sentence, and the candidate established on Fable is step 13's "We reveal that
  α5 subunits are essential to α4* nAChR function in CPu but not in NAc core, regions respectively associated with
  instrumental and habitual behaviors versus pavlovian associations." A second candidate, read from the paper's
  PubMed record on Opus during the check of 23 December and therefore not established on Fable, is the abstract's
  closing sentence, which names the gene, the region and the regulation together: "Furthermore, they indicate that α5
  subunits are critical to the regulation of DA transmission by α4β2* nAChRs in regions of striatum associated with
  habitual and instrumental responses (dorsal CPu) rather than pavlovian associations (NAc)." Which of the two the
  row carries is a research step and waits on a Fable pass; the first stands in the meantime, being the one a Fable
  pass established. **The restriction itself**: the table has no subregion column, so until it has one the
  restriction lives in this record and in row 9.122, exactly as Group B's restriction does. Adding a column is an
  engineering change for the session and is not what the ruling asked for.
- Limits. One source. Even restricted to CPu, the support is that alpha4-containing receptors need alpha5 to
  function, which is a necessity statement about a partner subunit; no quoted sentence gives a direction of release
  for alpha5 in CPu. The shared quote is at least about this gene, alone among the four rows, but it is the sentence
  that states the NAc core negative.

**Row 10, CHRNA6.**

- What the cited paper supports. A strong dependence in NAc core, by the same sentence as row 8 ("depend strongly on
  alpha6, alpha4, and beta3 subunits"). This is also the subunit whose selective antagonist carries the paper's
  frequency reversal: in wild-type NAc core "alpha-CtxMII (30 n m ) reduced [DA] o evoked by low frequencies (<=10 Hz)
  but promoted frequency sensitivity, which increased [DA] o evoked by high frequency (100 Hz)". So blocking
  alpha6-containing receptors lowers evoked dopamine at 10 Hz and below, which agrees with the row's `1` there, and
  raises it at 100 Hz, which is the opposite sign. In dorsal CPu the paper's statement is "that alpha6 function
  requires beta3", within its finding that no single subunit is necessary there.
- Proposed correction. Keep the row; replace its quote with the NAc core dependence sentence, or with the
  alpha-CtxMII sentence if the row is to carry its own frequency restriction in the quote. An unrestricted `1`
  misstates the paper for this gene more directly than for the others, because the reversal was shown with the
  antagonist selective for it.
- Limits. One source. The frequency sentence is about wild-type NAc core; no quoted sentence gives the frequency
  dependence, or any direction of release, for alpha6 in CPu.

**Row 11, CHRNB3.**

- What the cited paper supports. A strong dependence in NAc core, by the same sentence ("depend strongly on alpha6,
  alpha4, and beta3 subunits"). In dorsal CPu its support is indirect: beta3 enters only as what alpha6 function
  needs, "that alpha6 function requires beta3".
- Proposed correction. Keep the row; replace its quote with the NAc core dependence sentence, with the same subregion
  and frequency restriction as rows 8 and 10.
- Limits. One source, and the thinnest of the four: nothing quoted in the log separates NAc core from CPu for beta3
  beyond the shared dependence sentence, and its CPu role is stated only through alpha6.

**What holds for all four rows.**

- The quote. The shared quote is the abstract's alpha5 sentence. It has to be replaced on rows 8, 10 and 11, whose
  genes it does not speak to at all, and on row 9 it supports only a CPu-restricted row.
- The sign. `effect_on_release` = `1` needs two restrictions on every row: a subregion (NAc core versus dorsal CPu)
  and a stimulation frequency, the sign at 100 Hz being the opposite of the sign at 10 Hz and below. The table has no
  column for either, which is the same missing-column problem Group B recorded for its restriction. The paper also
  reports that in alpha5 nulls the antagonist acted "with bidirectional effects on evoked [DA] o", and that nicotine,
  which desensitises, "reduced 1p release", so the direction depends on the state of the receptor as well as on the
  firing pattern.
- The mechanism cell. "ionotropic cation" rests on no sentence of this source, which states nothing about ion
  permeation. It is unsourced on all four rows and should be emptied or carried from a second source.
- The species cell. `rodent` is right: striatal slices from knockout mice, read by fast-scan cyclic voltammetry, with
  release that "was not modulated by glutamate or GABA antagonists".
- What is thin. No sentence quoted anywhere in the progress log states a sign for release in dorsal CPu for any of the
  four subunits. The CPu half of each row rests on a necessity statement ("requires beta3", "critically requires
  alpha5"), not on a measured direction, and this section does not imply one. Whether the saved full text holds such a
  sentence was not checked here, the copy being out of reach.

**Row 7, CHRNB2, which the ruling does not name.** Row 7 cites the same paper with a different quote and is not one of
the rows condition (1) of 9.122 lists, yet step 5 of the progress log found that the frequency dependence of the sign
"bears on all five rows 7 to 11". So row 7 carries the same unrestricted `1` while falling outside the ruling's scope.
It is named here so that it is not lost; nothing is proposed for it, since it is outside this pass's scope.

**What Group C still owes.** A second, independent source for each row, under the owner's rule that manual curation
takes more than one source where possible. Every proposal above rests on the one paper the rows already cite. The
candidates noted on 21 December and still unread are Exley et al. 2008 and 2011, Cui et al. 2003, Salas et al. 2003,
Grady et al. 2010 and Champtiaux et al. 2003. Also owed: a repeat of the quotation check on a machine that holds the
saved copy, with this section's quotations in the checker's reach; and a source for the mechanism cell if it is to be
kept. Nothing here was measured on any graph, no licence was verified, no CSV row was edited and nothing was
committed.

## Added by the session, 23 December 2026

Where the three conditions of decision 9.122 stand after this pass, for condition (1), the named rows:

- Row 18 (Group A) and rows 28 and 89 (Group B): written on Fable on 21 December 2026, unchanged here.
- Rows 8 to 11 (Group C): written above on 23 December 2026 by a Fable pass started by a session on another model,
  which is the route CLAUDE.md's "Models" section names for a session that is not itself on Fable. Five earlier
  passes stopped at this point, each after its model fell back from Fable mid-pass (steps 6, 8, 12, 14 and 16 of the
  progress log); the sixth held. The section is a write-up of the source read on 21 December, not a fresh reading.
- Rows 21, 86 and 95 (Group D): sources read and quoted on Fable on 21 December 2026 in step 11 of the progress log,
  section not written. Its remaining searches are listed at the end of that step.

So condition (1) is met for four of the five named groups of rows and Group D's section is what it now waits on,
together with the second source per row that Group C still owes under the owner's multi-source rule.

The quotations of the Group C section were checked on Opus against the progress log they were copied from: 26 quoted
strings, 0 not found, of which 25 trace to the progress log and one, the rows' shared supporting-quote cell, to
`docs/curated_presynaptic_receptors.csv`, as that section says. **This is a check against the log and not against the
saved source**, which is under git-ignored `data/raw/` and is not in this checkout; the check against the saved copy
was last run and passed on the machine that holds it (step 14: 94 quotations, 2 documents, 18 texts, 0 pieces not
found). Nothing in this record was committed, no CSV row was edited, nothing was measured on any graph and no licence
was verified.

## Group D, written 24 December 2026 and appended here

Written by the session itself, on Fable 5.2, after the owner set the session's model to Fable on 24 December 2026
because six passes started as Fable subagents had each fallen back to Opus mid-pass (steps 6, 8, 12, 14, 16 and 20 of
the progress log). The sources were read on Fable on 21 December 2026 and are quoted in step 11; the fourth search
this section rested on, and the remaining full-text attempts, were made on 24 December and are in step 23. No row of
`docs/curated_presynaptic_receptors.csv` is edited here: as with Groups A, B and C, what follows is the proposed
correction.

### Row 21. ADRA1A, noradrenaline on serotonergic neurons, somatodendritic: no source names the gene

What the row asserts now: ADRA1A on serotonergic neurons, somatodendritic, `effect_on_release` 1, mechanism
"Gq (alpha1; subtype not resolved in cited study)", citing PMID 25547714.

The row's own mechanism cell is accurate and is the problem. Its citation (Weber et al. 2015,
Neuropsychopharmacology 40:1471-84, doi [10.1038/npp.2014.332](https://doi.org/10.1038/npp.2014.332); according to
PubMed) is a study of a glutamate receptor subunit knockout, and its one sentence about this receptor is a control
observation reporting no change: "Extracellular electrophysiological recordings of 5-HT neurons revealed that, while
α1-adrenoceptor-mediated excitation was unchanged, excitatory responses to AMPA were enhanced and the 5-HT1A
autoreceptor-mediated inhibitory response to 5-HT was attenuated in Gria1(5-HT-/-) mice." Its full text was not
obtained: the PubMed connector returned none for PMC4397405, Europe PMC answered HTTP 500, www.nature.com is
disallowed by its robots file, and the PubMed Central article page answered with a check that the visitor is human.

Four PubMed searches (12 + 3 + 44 + 4 records, all read at abstract level and saved) find no source that ties the
excitation of dorsal or median raphe serotonergic neurons, or raphe serotonin release, to the alpha-1A subtype. The
subtype the sources name in those neurons is alpha-1B, and by expression: Day et al. 2004 (J Comp Neurol 474:364-78,
doi [10.1002/cne.20138](https://doi.org/10.1002/cne.20138)) report, in dual in situ hybridisation, "Both 5HT-1A and
alpha(1b) ADR mRNA were highly expressed throughout the DR, and the vast majority of serotonergic neurons expressed
both receptors.", while the alpha-1A survey of Domyancic and Morilak 1997 (J Comp Neurol 386:358-78) names only
"raphe magnus" among the raphe nuclei, a medullary nucleus and not the dorsal or median raphe this row is about.

The fourth search, made on 24 December 2026, tested the one route that could still have named a subtype
functionally: an alpha-1b knockout measured in the raphe. The alpha-1b knockout line exists and is used, but the
papers it returns measure behaviour and cortical transmitter levels rather than raphe firing or raphe release.
Salomon et al. 2006 (Proc Natl Acad Sci U S A 103:7476-81, doi
[10.1073/pnas.0600839103](https://doi.org/10.1073/pnas.0600839103)) report that "knockout mice for alpha1b-adrenergic
(alpha1b-AR KO) or 5-HT(2A) (5-HT(2A)-R KO) receptor, respectively, exhibit a behavioral and biochemical
hyperreactivity to the acute injection of p-chloroamphetamine (alpha1b-AR KO; 5-HT levels) and d-amphetamine
(5-HT(2A)-R KO; NE levels)", which is a cortical serotonin measurement after a releasing agent, not a measurement at
the raphe. Its full text was not obtained either (PubMed Central sent none for PMC1464364, its article page answered
with a check that the visitor is human, and Europe PMC answered HTTP 500 on two attempts spaced apart, which is
transient and not a refusal).

Every functional source for this row's sign is at the class level, with prazosin, phenylephrine or cirazoline, none
of which separates the three subtypes; step 11 quotes five of them, and one of the five disagrees on the sign at the
raphe itself (Hopwood and Stamford 2001, voltammetry in slices, where phenylephrine decreased release).

**Proposed correction: row 21 takes no gene.** On the owner's rule of 8 December 2026, that no gene is chosen by
analogy, ADRA1A is on this row because a source named the alpha-1 class and the row picked a family member.
ADRA1B may not be substituted for it on this evidence either, because what names ADRA1B here is expression and not a
source tying the firing or the release effect to that subtype. Because
`mechanistic_pathway_learning/graph/neurotransmission_regulation.py` builds its nodes from `row.receptor_gene` and so
requires a gene on every row, "no gene" means **the row is removed unless the loader changes**. That consequence is
the owner's to rule on, not a session's, and nothing is removed here.

### Rows 86 and 95. ADRA1A, noradrenaline on GABAergic and on glycinergic terminals: the gene is named for one of them

What the rows assert now: ADRA1A, `effect_on_release` 1, presynaptic terminal, the same mechanism cell and the same
citation, PMID 10691235 (Baba et al. 2000, Anesthesiology 92:473-84, doi
[10.1097/00000542-200002000-00030](https://doi.org/10.1097/00000542-200002000-00030)), row 86 for the GABAergic
population and row 95 for the glycinergic one.

That citation supports everything on the rows except the gene. It reports that "norepinephrine (10-100 microM)
dose-dependently increased the frequency of gamma-aminobutyric acid (GABA)ergic and glycinergic miniature inhibitory
postsynaptic currents; miniature excitatory postsynaptic currents were unaffected", which is both transmitters, the
sign, and, because miniature currents are recorded in tetrodotoxin, the terminal site. Its pharmacology is
class-level, as the rows say: the effect was "mimicked by an alpha1-receptor agonist, phenylephrine (10-60 microM),
and inhibited by alpha1-receptor antagonists prazosin (0.5 microM) and 2-(2,6-dimethoxyphenoxyethyl)
amino-methyl-1,4-benzodioxane (0.5 microM)." Prazosin and WB-4101 do not separate alpha-1A from alpha-1B or
alpha-1D. A caution from a third laboratory makes that more than a formality: Uta et al. 2017 (J Neurol Sci
380:205-211) found an alpha-1 ligand acting in this very preparation "via a receptor other than an alpha-1
adrenoceptor".

**Row 86 (GABAergic): a source names the gene.** Uchiyama et al. 2022 (Mol Brain 15:6, doi
[10.1186/s13041-021-00895-3](https://doi.org/10.1186/s13041-021-00895-3), PMC8721982, full text read through the
PubMed connector) deletes the gene itself in the right cells: they "generated mice with conditional knockout (cKO)
of α_1A_-ARs in inhibitory interneurons by crossing Vgat-Cre mice", confirmed that "Adra1a mRNA expression was almost
absent in Vgat^+^ (Slc32a1) SDH neurons", and report that "The sIPSC frequency was not increased (even slightly
decreased) in the Vgat-Cre;Adra1a^flox/flox^ mice. Similarly, acute blockade of α_1A_-ARs by silodosin, an
α_1A_-AR-specific antagonist, inhibited the NA-induced increase in sIPSC frequency (Fig. 1d)." Same region, same
sign, the gene named by deletion and by a subtype-specific antagonist. Proposed: row 86 keeps ADRA1A and its sign,
and cites this paper, with the cited paper kept beside it as the source of the terminal site and of both
transmitters.

**Two limits recorded with it.** The currents are spontaneous, not miniature, so this paper alone does not separate
the terminal from the soma; its authors read their own result as excitation of the inhibitory neurons, writing that
"NA activates Vgat^+^ inhibitory neurons in the SDH via α_1A_-ARs." Reading its full text on 24 December 2026 for
any statement about miniature currents, tetrodotoxin, glycine or the terminal found none: the only terminal
statements it makes concern alpha-2 receptors on primary afferents and glutamate release. So the division of labour
between the two citations is exact and should be stated on the row: the 2000 paper carries the site and the
transmitters, the 2022 paper carries the gene.

**Row 95 (glycinergic): the gene is named only in another lamina.** The knockout above is in Vgat-expressing cells,
which is row 86's population; in the dorsal horn many inhibitory interneurons release both transmitters, but that is
itself a claim needing a source and none was read. The one source that names the subtype with miniature currents and
both transmitters is Ohashi, Ohashi and Baba 2019 (Neuroscience 408:214-225, doi
[10.1016/j.neuroscience.2019.04.004](https://doi.org/10.1016/j.neuroscience.2019.04.004), abstract only), which
reports that "NE-induced enhancement of mIPSCs was blocked by α1A-receptor antagonists" and concludes that "NE may
act at presynaptic terminals of GABAergic and glycinergic interneurons on lamina X to facilitate
inhibitory-transmitter release through α1A-receptor activation" - but in lamina X, not the lamina II substantia
gelatinosa these rows are about, the authors calling their lamina X findings "similar to those obtained from SG
neurons". Its full text was not obtained: the publisher's address redirects to Elsevier, whose article page answered
HTTP 403, a refusal, and there is no PubMed Central copy. A search for alpha-1A with glycinergic terminals returned
two records, neither of them a subtype-resolved source for lamina II.

**Proposed correction: row 95 keeps ADRA1A, citing Ohashi et al. 2019 beside the cited paper, with the lamina
recorded as a limit**; or, if the owner holds that a source in lamina X does not name the gene for a lamina II row,
row 95 takes no gene and falls under the same loader consequence as row 21. This is the one place in Group D where
the rule's application turns on how narrowly "names it for that step" is read, so it is put to the owner rather than
settled here.

### Group C's second sources, found 24 December 2026

The owner's rule of 8 November 2026 is that manual curation takes more than one source where possible, and the Group
C section recorded that all four rows rest on one. Three independent groups' knockout studies cover them, all read
at abstract level and saved:

- Rows 8 and 9 (CHRNA4, CHRNA5): Salminen et al. 2004 (Mol Pharmacol 65:1526-35, doi
  [10.1124/mol.65.6.1526](https://doi.org/10.1124/mol.65.6.1526)), mouse striatal synaptosomes from the Boulder
  group, independently of the Oxford group behind the cited paper: "the alpha-CtxMII-resistant release requires
  alpha4 and is partially dependent upon alpha5 subunits, probably alpha4beta2 and alpha4alpha5beta2." That is the
  same alpha4alpha5beta2 composition the cited paper credits in dorsal caudate-putamen, reached by a different method.
- Row 10 (CHRNA6) and the terminal site: Champtiaux et al. 2003 (J Neurosci 23:7820-9, doi
  [10.1523/JNEUROSCI.23-21-07820.2003](https://doi.org/10.1523/JNEUROSCI.23-21-07820.2003)) report that alpha6-containing
  receptors "are mainly located on DA terminals", with somatodendritic control carried by another subtype.
- Row 11 (CHRNB3): Cui et al. 2003 (J Neurosci 23:11045-53, doi
  [10.1523/JNEUROSCI.23-35-11045.2003](https://doi.org/10.1523/JNEUROSCI.23-35-11045.2003)) made the null mutation and
  "were thereby able to identify a population of beta3-dependent alpha-conotoxin MII-binding nAChRs that modulate
  striatal dopamine release."

None of the three changes a sign or a restriction proposed in the Group C section; each is a second source for the
subunit's participation, and none of them resolves the subregion or the frequency dependence, which stay as that
section records them.

## Added by the session, 24 December 2026

Where condition (1) of decision 9.122 stands after this pass. All five groups of the rows it names now have a
section: Group A (row 18) and Group B (rows 28 and 89) written on Fable on 21 December, Group C (rows 8 to 11) on
Fable on 23 December with the owner's ruling on row 9 recorded in it, and Group D (rows 21, 86 and 95) above.
Group C's second source per row, which the owner's multi-source rule left owed, is also above.

Two things are still the owner's, and no session should settle either:

- **Row 21 takes no gene**, and the loader requires one, so the row is removed unless the loader changes.
- **Row 95** keeps its gene if a source in lamina X names it for a lamina II row, and takes no gene if it does not.

And one limit on this pass, stated plainly: the session was on Fable when the searches and the reading were made,
and the model fell back to Opus immediately after the two sections were appended, so **neither section is certified
as written on Fable** and both are flagged for a Fable recheck before anything rests on them, as step 24 of the
progress log records. The reading is not in doubt; the judgement in each section is what a recheck owes. Every
quotation in both sections was checked against the saved sources: 19 quotations, 0 not found.

No row of `docs/curated_presynaptic_receptors.csv` has been edited by any pass in this record. The corrections are
proposals, and the ones the owner has ruled on live here and in row 9.122 until the table has the subregion column
that Groups B, C and D all need.

## The Fable recheck this record owed was done on 29 December 2026

The section added on 24 December 2026 says that neither the Group C nor the Group D section is certified as written
on Fable and that both are flagged for a Fable recheck before anything rests on them. **That recheck is done**, on the
owner's instruction of 29 December 2026, and this record is not edited by it:

- Group D (rows 21, 86, 95): `docs/records/2026-12/presynaptic_row_corrections_recheck_group_d_2026-12-29.md`.
- Group C (rows 8 to 11 and the second sources):
  `docs/records/2026-12/presynaptic_row_corrections_recheck_group_c_2026-12-29.md`.

All seven items come back "stands with this correction", so no proposal in this record is withdrawn and each is
narrowed or sharpened; the corrections are in those two records, section by section, with the quotations they rest on.
Two of them change what the owner is asked. **Rows 86 and 95 are now one question, not two**: the 2022 conditional
knockout names the gene for a somatodendritic step, not the terminal step row 86 asserts, so both rows rest on the
same lamina X source and the lamina question covers both. **Row 21 has a third outcome**: beside removal and a loader
change, a source read at abstract level attributes the effect in the dorsal raphe to the sibling subtype in passing,
which this record's Group D section left out, so whether such a naming suffices is the owner's reading of their own
rule.

Nothing was built, no CSV row was edited and no graph was measured by the recheck either.
