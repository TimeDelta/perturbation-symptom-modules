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
