# Fable's answers to sheet Nos. 24 to 36: the merged calcium-store steps (M1 to M4) and the changed reactions (C1 to C14)

Written on Fable 5.2 (`claude-fable-5-2`) on 8 December 2026, for the owner's answers "5-36 ask Fable" to the question
sheet `owner_questions_1208.md`. **These are recommendations for the owner to confirm. Nothing here is ruled, recorded
or built**, and nothing was written to `docs/open_decisions.md`, the records, the configs or the code. The owner chose
"Back to me first (Recommended)", so each answer comes back before it is recorded.

**What was read.** Each sheet entry (Nos. 24 to 36) whole, with Nos. 1 and 72 to 78 and the sheet's groups 6.13 and
6.14; the item 21 record (`item21_9151_transmitter_calcium_changes_2026-12-08.md`: sections 1, 4, 5, 12, 13, 14, 18's
finding F5 and 19, with the M and C lines of its check) and the Golgi pair record
(`golgi_calcium_pair_2026-12-08.md`, sections 1 to 10). The record's saved Chen et al. 2023 full text was re-opened.
New sources were read where a question was open for want of one: 41 PubMed records as abstracts (not all of them
bore on a question), four full texts, and one UniProt answer. They are listed per question; the progress log (`C_item21_M_C.progress.md`) has every
search, and `C_item21_M_C_pages/` the saved copies.

**Graph the statements are about.** No graph on Human-GEM v2.1.1 exists. Every statement about "the graph" below is a
reading of the two model files and of `main`'s code as the item 21 record reads them, not a measurement.

**How the owner's answers to Nos. 1 to 4 bear on all thirteen.**

- No. 1, "1 group 1 and the changed reactions only": C1 to C12 are changed reactions, so the rebuild waits for the
  owner's rulings on them. **C13 and C14 (No. 36) are added reactions, and M1 to M4 (Nos. 24 to 27) concern added
  reactions too** (MAR20212, MAR20214, MAR20215). The owner's words name "the changed reactions" and not added ones,
  and the record states no block on the rebuild for M1 to M4. Whether the rebuild also waits for these six is the
  owner's to say; it is raised once here and again in the two sections it touches most.
- No. 2 (the cyclase questions) and No. 4 (the pores of item 37a) do not bear on any of the thirteen.
- No. 3, "3 accept suggestions" and "Yes, option (i)": MAR11311 takes no genes. It does not bear on the thirteen.
  The Golgi pair (No. 72) is a separate question and is still open; M2 depends on it.

**Licences, in one place.** Human-GEM: CC BY 4.0 (the record's section 1 quotes `LICENSE.md` at tag `v2.1.1`).
UniProt: "UniProt resources are available under a CC-BY (4.0) license" (UniProt Consortium 2021, as the record's
section 19.4 verified it). Reactome v98: **unverified**, as the record states; the address for the owner is
`https://reactome.org/license`. Papers: a licence sentence is quoted below for each full text read. For a paper read
only as its PubMed abstract no licence sentence was read, and those are marked "licence not verified". The PubMed
connector's copyright tool answered `RATE_LIMIT_EXCEEDED` on three tries on 8 December 2026 (transient, not a
refusal) and answered on the fourth, for four of them: it holds no licence for Yu 1993, Wang 2000 or Cohen and
Collins 1970 ("source": "not_available") and for Sharp 1993 only the rights line "© 1993 by Society for
Neuroscience". The other abstract-only papers were not asked again, and the publisher's page of none was read; the
DOI of each is in `C_item21_M_C.bib` for the owner to open if a licence is wanted. Only short quotations are used
and nothing of any paper enters the repository.

---

## No. 24. Item 21 transmitter and calcium record: M1

**1. The question.** Section 12 (line 845): "SERCA merged node: with or without the luminal proton countertransport"

**2. Recommended answer.** The first listed option: the proposed node **with** the luminal proton countertransport,
`2 Ca2+[c] + ATP[c] + H2O[c] + 2 H+[r] -> 2 Ca2+[r] + ADP[c] + Pi[c] + 3 H+[c]`, one-way, genes ATP2A1, ATP2A2 and
ATP2A3, Reactome's five regulators kept, luminal calcium on the 9.75 ER store pool.

**3. Reasoning and evidence.** SERCA is a calcium-proton exchanger and not a plain calcium pump: the two luminal
protons are part of each transport cycle, and leaving them out states a transport that moves four positive charges
uncompensated, where the measured one is partly compensated. So the form with the protons is the one closer to
physiology. The count of two is measured, not only curated:

- Yu, Carroll, Rigaud and Inesi 1993 (PMID 8388268, Biophys J 64(4):1232-1242; **abstract only**, PubMed connector;
  licence not verified), the pump rebuilt into liposomes tight enough to measure both fluxes: "Countertransport of
  one H+ per one Ca2+ was demonstrated", and "net positive charge displacement was produced by Ca2+ transport". One
  proton per calcium is two protons for the two calcium ions of a cycle, which is the record's proposed number, and
  the pump stays electrogenic, which is Reactome's "partial charge balancing".
- Levy, Seigneuret, Bluzat and Rigaud 1990 (PMID 2174042, J Biol Chem 265(32):19524-19534; **abstract only**, cut
  off by PubMed at 400 words before any ratio; licence not verified): "Additional evidence that the Ca2+ pump of
  sarcoplasmic reticulum operated as a Ca2(+)-H+ countertransport was provided by measurements of ATP-dependent
  intraliposomal alkalinization". It confirms the exchange and gives no number in the part read. The two papers
  share an author (Rigaud), so they are not two independent laboratories.
- Reactome R-HSA-427910, as the record quotes the held v98 export: "There is a counter transport of two or possibly
  three protons ensuring partial charge balancing." (licence unverified, above).

So "two or possibly three" has a measured value of two behind it. Both papers studied the skeletal-muscle pump
(ATP2A1); no measurement of the ratio for ATP2A2, the pump of neurons, was read, and applying it to all three genes
is an inference from one pump family.

The choice is not made for a numerical reason. In the graph the two forms differ only in currency edges (the
record's lines 383-384), so nothing propagates differently; the reason to write the protons is that the node then
states what the pump does.

**4. Confidence.** High that the exchange belongs on the node; moderate for the number two (one measurement read as
an abstract, on ATP2A1). The answer would change if a measurement at the pH of the ER lumen gave a different count,
or if the owner prefers that a currency participant be written only when its count is measured for the neuronal
isoform; then option (iii), without the luminal protons, is the fallback and the node's note should say that the
exchange exists and is not written.

**5. Moot or conditional.** Not moot. It rests on the owner's words of 8 December 2026 on the shared steps, "I
don't mean have two nodes in the graph. I meant have one node based on the two sources obviously.", which are not
yet in row 9.151 (No. 78); if the owner does not confirm the reading "one merged reaction node per shared step",
M1 falls away. MAR20212 is an added reaction, so the owner's answer to No. 1 does not say whether the rebuild waits
for it.

**6. For the owner beyond confirming.** Whether the rebuild waits for the merged nodes (see the note above). The
record's engineering finding F3 bears on that: v2.1.1 adds Ca2+[r] to Human-GEM, and unless the importer sends it to
the 9.75 store pool the rebuild would carry a second luminal calcium node beside the pool.

---

## No. 25. Item 21 transmitter and calcium record: M2

**1. The question.** Section 12 (line 846): "SPCA merged node: where its product lands"

**2. Recommended answer.** It depends on how the Golgi pair (No. 72) is ruled, so the answer is given under each
case:

- **If No. 72 is ruled (ii) (the pair stays on the currency node) or (iii) (the pair is left out): option (a).** The
  merged node's product stays the Golgi-lumen calcium as a currency sink, as on `main`.
- **If No. 72 is ruled (i) (a new Golgi store pool): option (b).** The product is that pool. In that case the SPCA
  node is the pool's one filling edge with direct support in neurons, and the compartment it fills is the SPCA1-only,
  trans side of the organelle; that bears on No. 75 (Q3) and is said there, not decided here.
- **Until No. 72 is ruled: option (a)**, which is what the record proposes ("The pass does not move it.").

The merged node itself is the same in every case: `Ca2+[c] + ATP[c] + H2O[c] -> Ca2+[Golgi lumen] + ADP[c] + Pi[c]
+ H+[c]`, one-way, genes ATP2C1 and ATP2C2.

**3. Reasoning and evidence.** A neuron does have a store filled by SPCA1: Sepulveda et al. 2009 (PMID 19793975;
read in full by the Golgi pair record, its section 4.1) found in mouse hippocampal neurons that silencing SPCA1 cut
the store that thapsigargin leaves "from 0.082 +/- 0.011 in control cells to 0.022 +/- 0.003 in SPCA1-interfered
neurons", "a significant reduction (76%) in this SERCA-independent, presumably mainly Golgi-derived Ca2+ release".
So a currency sink discards something real, and by physiology alone a pool is the closer form. Option (a) is still
recommended while no release step is ruled, for this reason, which is not a numerical one: a pool with one edge in
and none out holds calcium that can never return to the cytosol, so in the graph it behaves exactly as the sink
does and adds a node that states a store without the behaviour of one. That is the reasoning of decision 9.75 ("a
Golgi pool would be a sink with one edge"), and it still holds on the neuronal evidence: the Golgi pair record found
no release from the Golgi shown in a neuron (its section 5), and in the trans-Golgi "Ca2+ uptake is solely dependent
on the expression of SPCA1 whereas the SERCA is excluded" with the compartment "insensitive to IP3" (Lissandron et
al. 2010, HeLa cells, the record's section 3.1). What is given up under (a) is stated here so that it is not lost:
the neuron's SPCA1-filled store is not represented as a store.

*On the stoichiometry, which the record asks the owner to read M2 knowing.* The record's section 19.3 withdrew
UniProt's line as a source for 1 Ca2+ per ATP. This pass looked for a transport measurement and did not find one:
two PubMed searches (SPCA or PMR1 with stoichiometry or single-site wording, and with kinetics against SERCA1a)
returned nothing that states a ratio; Dode et al. 2005 (PMID 16192278, abstract) compares rates and
affinities with SERCA1a and gives no ratio; and the record's saved full text of Chen et al. 2023 (PMC9984183,
re-opened; licence sentence in the article: "Distributed under a Creative Commons Attribution NonCommercial License
4.0 (CC BY-NC)") holds no sentence on calcium moved per ATP, only the single binding site ("corresponding to the
second Ca2+-binding site in sarco/endoplasmic reticulum Ca2+-ATPase (SERCA)", abstract). So the ratio rests, as the
record says, on two curated models and one structure. The recommendation is to keep 1 Ca2+ per ATP: a pump with one
binding site cannot carry two ions per cycle, nothing read gives another number, and no alternative form is on
offer. The node's note should say that the ratio is structural and not measured.

**4. Confidence.** High for the conditional answer (the product follows the Golgi ruling). Moderate for the ratio. A
transport measurement of calcium per ATP for SPCA1 would settle the ratio; a release from the Golgi shown in a
neuron would make option (b) the answer even without a ruling on the pair.

**5. Moot or conditional.** Conditional on No. 72 as set out above, and on the owner's words of 8 December 2026 on
the shared steps being confirmed as read (No. 78). Not touched by Nos. 1 to 4, except that MAR20214 is an added
reaction and so is not named by the answer to No. 1.

**6. For the owner beyond confirming.** The Golgi ruling itself (No. 72, with Nos. 73 to 77), which this pass was
not asked to answer. Nothing else.

---

## No. 26. Item 21 transmitter and calcium record: M3

**1. The question.** Section 12 (line 847): "ER release: two nodes by channel family, or one". Section 5.3 heading
(line 420): "ER release: one node or two (put to the owner, not chosen)"; line 444: "**Question M3 for the owner.**"

**2. Recommended answer.** **Option A**: two nodes, each merged with Human-GEM's genes for its family. `RCT_169683`
keeps ITPR1, ITPR2 and ITPR3 and `RCT_2855020` keeps RYR1, RYR2 and RYR3, each citing Human-GEM as a second source;
MAR20215 is not imported as a third node.

**3. Reasoning and evidence.** The two channel families are opened by different signals, sit in different neurons
and in different parts of a neuron, and in at least one central neuron draw on stores that behave as two. One node
would make a ryanodine-receptor perturbation and an IP3-receptor perturbation the same input, and would let IP3 gate
release through ryanodine receptors, which no source read supports. Beyond the record's sources (UniProt's function
lines for the six proteins, Reactome's separate regulators, Mak and Foskett 2015), this pass read three in neurons:

- Chen-Engerer et al. 2019 (PMID 31324793, Nat Commun 10(1):3223; full text through Europe PMC, PMC6642203, saved
  `C_item21_M_C_pages/public/a7cda277ad926619.txt`, read by keyword and not end to end; licence sentence: "This
  article is licensed under a Creative Commons Attribution 4.0 International License"): "We now demonstrate that in
  hippocampal CA1 pyramidal neurons IP3- and Ry-receptors are associated with two functionally distinct intracellular
  Ca2+ stores, respectively. While the IP3-sensitive Ca2+ store refilling requires Orai2 channels, Ry-sensitive Ca2+
  store refilling involves voltage-gated Ca2+ channels (VGCCs)."
- Sharp et al. 1993 (PMID 8392539, J Neurosci 13(7):3051-3063; abstract only; licence not verified), another
  laboratory, by antibody staining of rat brain: "IP3R is enriched in cerebellar Purkinje cells and hippocampal CA1
  pyramidal cells, while RyR is present at relatively low levels in these cells", and "Electron microscopy in the
  hippocampus reveals RyR in axons, dendritic spines, and dendritic shafts near dendritic spines while IP3R is
  primarily identified in dendritic shafts and cell bodies."
- Abdul-Ghani et al. 1996 (PMID 8899638, J Neurophysiol 76(4):2691-2700; abstract only; licence not verified), a
  third laboratory, rat dentate granule neurons: "In addition to the pool of intracellular Ca2+ that is mobilized by
  IP3, there is a distinct pool that is responsible for Ca(2+)-triggered Ca2+ release and is blocked by ryanodine or
  dantrolene."

The owner's words fit option A as the record says: each of two steps has one node built from the two sources.
Option A also leaves the graph's two release nodes as they are on `main`, so nothing is rebuilt for it.

**4. Confidence.** High. The answer would change only if the owner means by "one node" all ER release as one step,
which the record's reading of the words leaves open, or if a source showed that in neurons the two families are
gated together, which nothing read suggests.

**5. Moot or conditional.** Not moot. It rests on the owner's words of 8 December 2026 on the shared steps being
confirmed as read (No. 78). M4's option T2 is possible only under option B, so choosing A removes T2. MAR20215 is an
added reaction, not named by the answer to No. 1.

**6. For the owner beyond confirming.** One thing the new reading raises, which is not M3 and is not proposed on
here: Chen-Engerer 2019 reports two functionally separate stores in CA1 pyramidal neurons, where the graph has one
ER store pool (decision 9.75) that both release nodes empty. The paper itself notes that the earlier view rests on
Purkinje neurons ("the hypothesis of Ry and IP3 receptors sharing the same Ca2+ pool is solely based on IP3 uncaging
experiments in cerebellar Purkinje", followed by its reference 4) and that the separation is "unexpected in view of the evidence that the ER
forms a continuous network in neurons", and a commentary asks whether both stores are in the ER at all (Peng and
Petersen 2019, PMID 31623868, abstract). It is one laboratory in one cell type. Whether the owner wants it looked at
as a question about the 9.75 pool is theirs to say; option A is the right answer to M3 either way, since two nodes
are needed before two stores could be.

---

## No. 27. Item 21 transmitter and calcium record: M4

**1. The question.** Section 12 (line 848): "TMCO1". Section 5.4 heading (line 458): "Where TMCO1 belongs"; line
489: "**Question M4 for the owner (options, not chosen).**"

**2. Recommended answer.** **(T1)**: a node of its own, "ER calcium leak through TMCO1", `Ca2+[ER store] -> Ca2+[c]`,
gene TMCO1, with no IP3 edge and no cytosolic-calcium gating edge, and with the dispute over the mechanism written
in the node's evidence note. (T2) is ruled out by the recommendation of option A for M3, and would be wrong under
option B as well.

**3. Reasoning and evidence.** What the graph needs to state is the direction of the effect: with TMCO1 lost, the
ER store overfills and releases more when emptied. That is shown by two laboratories in cells, and the gene's loss
has a neurological phenotype in people, so leaving the gene out of the calcium store (T3) omits something the
sources support, for want of one kind of evidence the graph does not ask of its other single-gene steps.

- The channel's describers: Wang et al. 2016 (PMID 27212239, Cell 165(6):1454-1466; **abstract only**, re-read
  through the PubMed connector; no PMC copy; licence not verified): TMCO1 "actively prevents Ca(2+) stores from
  overfilling", "forms a Ca(2+)-selective ion channel on giant liposomes", and "TMCO1 knockout mice reproduce the
  main clinical features of human cerebrofaciothoracic (CFT) dysplasia spectrum ... and exhibit severe mishandling
  of ER Ca(2+) in cells." Its MeSH terms include "Intellectual Disability" and "Ataxia".
- An independent laboratory: Bong et al. 2024 (PMID 39353922, full text read by the record, section 5.6; CC BY 4.0
  by the sentence the record quotes): "TMCO1 silencing also increased the endoplasmic reticulum Ca 2+ levels with
  CPA treatment", and "TMCO1 silencing did not significantly increase peak Ca 2+ levels after ATP-mediated Ca 2+
  store release". The second sentence is why T2 is wrong: the receptor-driven release is unchanged, so TMCO1 is a
  step apart from the IP3 receptors.
- The brain, from human genetics (abstracts read by this pass; licences not verified): loss of TMCO1 causes "a
  multiple congenital anomaly and intellectual disability syndrome" (Alanay et al. 2014, PMID 24194475), with
  epilepsy "as a characteristic feature of this syndrome" in a later family (Sharkia et al. 2019, PMID 31102500). So the gene matters to the human brain. These papers do not
  show by what mechanism.
- Against the channel reading: McGilvray et al. 2020 (PMID 32820719, full text read by the record): "Cells lacking
  TMCO1 show defects in Ca 2+ handling, which has led to the proposal that TMCO1 functions as a Ca 2+ -channel."
  The calcium effect could be indirect, through the making of other membrane proteins. And no source read measures
  store calcium in a neuron with TMCO1 changed: this pass's PubMed search (TMCO1 with neuron, brain or astrocyte; 13
  records, all read as abstracts) found none, and the one neuronal experiment the record found is a null on neurite
  length (Yang et al. 2022).

T1 states the effect the two functional sources agree on, whichever mechanism is right, and its form fits the
sources: a leak that grows with the store's content, which the store pool's mass action supplies, though the
sources describe a threshold ("in response to ER Ca(2+) overloading") and a mass-action edge is graded. T3 would be
the choice if the standard were a measurement in a neuron; that standard was set for the Golgi pair by its own
question (a store with a way in and a way out in neurons), and this case is decided on its own evidence, as the
record says of the hold-out for MAR01389.

**4. Confidence.** Moderate, the lowest of the thirteen. T1 would give way to T3 if Wang 2016's full text showed the
store overfilling to be weaker than its abstract says, if a study showed the calcium effect to follow from the
translocon role, or if a neuronal measurement found the store unchanged without TMCO1. It would be strengthened by
any measurement of store calcium in a neuron or astrocyte lacking TMCO1.

**5. Moot or conditional.** Not moot. T2 depends on M3 (possible only under its option B). The whole question rests
on the owner's words of 8 December 2026 on the shared steps being confirmed as read (No. 78). MAR20215 is an added
reaction, not named by the answer to No. 1.

**6. For the owner beyond confirming.** **A page only the owner can open:** Wang et al. 2016,
`https://doi.org/10.1016/j.cell.2016.04.051` (the publisher's page refused the reader by its robots file on 8
December 2026, as the record's section 18 states, and the refusal is respected). What to look for: the size of the
store overfilling in the knockout cells, in which cells it was measured, and whether any was a neuron. T1 as
recommended rests on that paper's abstract, on Bong 2024 and on UniProt, and the owner may prefer T3 until the full
text is read.

---

## No. 28. Item 21 transmitter and calcium record: C1

**1. The question.** Section 12 (line 850): "MAR07752 (GABA, cytosol to nucleus)"

**2. Recommended answer.** **(i)**: adopt v2.1.1, `4-aminobutyrate[c] <=> 4-aminobutyrate[n]`, reversible. No
corrections row is needed.

**3. Reasoning and evidence.** GABA is a molecule of 103 Da and the nuclear pore's barrier concerns
macromolecules, so GABA passes in both directions. The v2.0.1 form is the unphysiological one in a way that matters
to propagation: a one-way step into a compartment with no other reaction is a drain that removes cytosolic GABA and
never returns it, while the reversible form is a small reservoir that comes to balance with the cytosol. Option
(iii), dropping the reaction because it leads nowhere, would be a choice for tidiness and not for physiology, and
would need its own justification; the reversible form costs nothing and states what happens.

- Timney et al. 2016 (PMID 27697925, abstract, as the record quotes it; yeast): the pore "forms a soft barrier to
  passive diffusion that intensifies gradually with increasing molecular mass".
- Upstream, pull request 1105: "flagged nuclear diffusions reversible" (Human-GEM, CC BY 4.0).

**A second source was looked for and not found.** Four PubMed searches for a review or measurement of small
molecules crossing the nuclear pore returned nothing (the wordings are in the progress log); that is a failure of
the search terms and not evidence of absence. As the record says, no source read measures GABA in a nucleus. The
answer rests on one paper on the pore, on upstream, and on the size of the molecule.

**4. Confidence.** High for the direction (reversible over one-way), on thin evidence specific to GABA. It would
change only if a source showed a barrier to small solutes at the nuclear envelope, which would contradict the one
paper read.

**5. Moot or conditional.** Not moot. It is a changed reaction, so under the owner's answer to No. 1 the rebuild
waits for the ruling on it.

**6. For the owner beyond confirming.** Nothing.

---

## No. 29. Item 21 transmitter and calcium record: C2-C5

**1. The question.** Section 12 (line 851): "MAR04554, MAR06742, MAR06744, MAR06807 (condensations with
formaldehyde)"

**2. Recommended answer.** **(i) for each of the four**, decided one by one: adopt v2.1.1's one-way, spontaneous
condensation `amine + formaldehyde -> product + H2O`. No corrections row is needed.

| | reaction | amine | answer | sources for the direction |
|---|---|---|---|---|
| C2 | MAR04554 | serotonin | (i) | Musshoff 1996; Tandler 1986 (chemistry only) |
| C3 | MAR06742 | noradrenaline | (i) | Musshoff 1996; Cohen and Collins 1970 |
| C4 | MAR06744 | adrenaline | (i) | Musshoff 1996; Cohen and Collins 1970 |
| C5 | MAR06807 | dopamine | (i) | Musshoff 1996; Maruyama 2001; Cohen 1972 |

**3. Reasoning and evidence.** In each case the amine and formaldehyde close a ring, and every source read
describes the product forming from the amine; none describes the product giving the amine back. v2.0.1's reversible
form lets the graph make a transmitter from its condensation product, a synthesis route with no source. The record
found two sources for dopamine and one (Musshoff 1996) for the other three; this pass looked for a second for each.

- C3 and C4. Cohen and Collins 1970 (PMID 5461272, Science 167(3926):1749-1751; abstract, three sentences, read
  whole; licence not verified), a different laboratory from Musshoff's: "Epinephrine and norepinephrine condensed
  with acetaldehyde or with formaldehyde in dilute aqueous solution at neutral pH and room temperature to form
  1,2,3,4-tetrahydroiso-quinoline alkaloids. Similar condensation reactions occurred in cow adrenal glands perfused
  with dilute aldehyde solutions at 37 degrees C." That is a second source for the direction and for no enzyme,
  for both amines, in tissue. For noradrenaline, Collins and Origitano 1983 (PMID 6644300, abstract) also names the
  product, "a TIQ derived from norepinephrine and formaldehyde"; Collins is an author of both, so it adds no
  independent laboratory.
- C5. Beside the record's two sources, Cohen, Mytilineou and Barrett 1972 (PMID 5061251, abstract; licence not
  verified): the product "can be formed by condensation of dopamine with formaldehyde".
- C2. Tandler et al. 1986 (PMID 3733473, Histochemistry 85(1):67-72; abstract; licence not verified): the
  serotonin-formaldehyde conjugate "has the configuration of a tetrahydro-beta-carboline (THBC) ring structure",
  formed "in vitro and in tissues" (formaldehyde-fixed raphe neurons). This is fixation chemistry and not
  metabolism: it is a second source for what serotonin and formaldehyde form, not for the reaction in a living
  cell. For the living case serotonin still rests on Musshoff 1996 alone (PMID 8891913, abstract: "the serotonine
  condensation product 6-hydroxy-1,2,3,4-tetrahydro-beta-carboline" in human urine).

No source read measures the reverse reaction for any of the four. That the ring closure is not reversed in the
cell is the general chemistry of this condensation (a carbon-carbon bond is made) and is not taken from a source
read here.

**4. Confidence.** High for C3, C4 and C5; moderate to high for C2, where the second source is chemistry in fixed
tissue. Any of the four would change if a source showed its product reopening to the amine in tissue.

**5. Moot or conditional.** Not moot. All four are changed reactions, so the rebuild waits for the rulings on them
under the owner's answer to No. 1.

**6. For the owner beyond confirming.** Nothing.

---

## No. 30. Item 21 transmitter and calcium record: C6

**1. The question.** Section 12 (line 852): "MAR03848 (glycine to peroxisome gains PXMP2)"

**2. Recommended answer.** **(i)**: adopt, with PXMP2 as the catalyst of `glycine[c] <=> glycine[x]`, and a note on
the reaction that PXMP2 is one route of at least two. No corrections row is needed. This answers MAR03848 only.

**3. Reasoning and evidence.** Glycine (75 Da) crosses the peroxisomal membrane through unspecific pores, PXMP2 is
the one such pore identified, and losing it restricts the membrane's permeability in part. Neither option states
that exactly. Under (i) a change in PXMP2 changes glycine's passage, which is right in direction and overstated in
size, since passage continues without it. Under (ii) no gene bears on the passage, which says nothing where the
sources say something. (i) is the closer of the two. A gene rule cannot say "PXMP2 or a route with no gene", so the
overstatement is recorded in the note and not in the rule.

- Rokka et al. 2009 (PMID 19352492, PLoS One 4(4):e5090; **full text** read through the PubMed connector and
  Europe PMC, PMC2662417, saved `C_item21_M_C_pages/pmc_fulltext_PMC2662417_rokka2009.json` and
  `public/ef36d44bbbc7eb2a.txt`, read by keyword and not end to end; licence sentence: "This is an open-access
  article distributed under the terms of the Creative Commons Attribution License"): "The Pxmp2 knock-out mouse
  model allowed us to collect additional evidence for the presence of at least two types of channels in mammalian
  peroxisomes"; "Such a channel allows nearly free diffusion of ions and non-electrolytes with molecular masses of
  up to 200-300 Da across the membrane"; and, in the membranes of the knockout, "the fluctuations with a conductance
  increment of 1.3 nS in 1.0 M KCl were lost" while a 2.5 nS activity is reported beside it in the wild type.
  Glycine is named only as an example of a small solute (the legend of its Figure S7) and as the peroxisomal
  product of glycolic acid; its passage was not measured. All the functional work is on mouse liver.
- Antonenkov and Hiltunen 2006 (PMID 17045662, abstract; licence not verified): "the mammalian peroxisomal
  membrane is freely permeable to small solute molecules owing to the presence of pore-forming channels." This is
  the laboratory of Rokka 2009, and UniProt Q9NR77's line ("may contribute to the unspecific permeability of the
  peroxisomal membrane") rests on the same work. **So every source for PXMP2 as a pore traces to one laboratory**;
  no independent second source was found.

**4. Confidence.** Moderate. The answer would change to a wider gene rule if the second channel is identified by a
source (the rule would then be PXMP2 or that gene), and the edge would matter little in the neuronal graph if PXMP2
is not expressed in brain, which no source read here states either way and which the expression flag decides.

**5. Moot or conditional.** Not moot; a changed reaction, so the rebuild waits for its ruling under No. 1. It is
tied to question C6b (sheet No. 71), which is not among the questions put to this pass: whether a peroxisomal pore
counts as a "pore" under decision 9.112. If the owner rules there that it does, the 9.112 switch governs how this
reaction is treated and the catalysis edge recommended here is read with that ruling.

**6. For the owner beyond confirming.** The same gene was added by upstream to 40 reversible peroxisomal
transports (the record's section 13.3). Only MAR03848 is in the sheet, because only it touches a transmitter node.
Under "Related decisions are decided one by one" this answer is not a ruling on the other 39; whether they are put
to the owner is the owner's to say.

---

## No. 31. Item 21 transmitter and calcium record: C7

**1. The question.** Section 12 (line 853): "MAR08433 (glycine cleavage product renamed)"

**2. Recommended answer.** **(i)**: adopt the protein-bound product, "[protein]-N6-(S-aminomethyldihydrolipoyl)
lysine", with MAR08434 changing with it.

**3. Reasoning and evidence.** In the glycine cleavage system the aminomethyl group never leaves the H protein:
it is carried on the protein's lipoyl arm from the P protein to the T protein. A free "S-aminomethyldihydrolipoamide"
is not an intermediate of the system. Two independent sources:

- UniProt P23378 (GLDC), as the record quotes its saved row: "N(6)-[(R)-lipoyl]-L-lysyl-[glycine-cleavage complex H
  protein] + glycine + H(+) = N(6)-[(R)-S(8)-aminomethyldihydrolipoyl]-L-lysyl-[glycine-cleavage complex H protein]
  + CO2" (CC BY 4.0).
- Kikuchi et al. 2008 (PMID 18941301, Proc Jpn Acad Ser B 84(7):246-263, a review; abstract read; licence sentence
  read in the article's Europe PMC copy, PMC3666648, saved `public/d4fa643feb4eb5fd.txt`: "This is an open access
  article distributed under the terms of the Creative Commons Attribution License"): "H-protein, a protein that
  carries the aminomethyl intermediate and then hydrogen through the prosthetic lipoyl moiety", and "aminomethyl
  moiety bound to lipoic acid of H-protein represents the intermediate".

**4. Confidence.** High. Nothing read supports the free form.

**5. Moot or conditional.** Not moot; a changed reaction under No. 1.

**6. For the owner beyond confirming.** Nothing.

---

## No. 32. Item 21 transmitter and calcium record: C8

**1. The question.** Section 12 (line 854): "MAR08607 (no longer makes glutamate; KYAT1)"

**2. Recommended answer.** **(i)**: adopt v2.1.1, `4-methylthio-2-oxobutanoic acid[c] + glutamine[c] ->
2-oxoglutaramate[c] + methionine[c]`, gene KYAT1. The reaction no longer makes glutamate.

**3. Reasoning and evidence.** A transaminase moves glutamine's alpha-amino group to the keto acid. What is left of
glutamine still carries its amide, so the product is 2-oxoglutaramate; glutamate would need the amide removed as
well, which is a second reaction (and v2.0.1's form had to consume two protons to balance). The lost glutamate edge
was not physiology. The product goes on to 2-oxoglutarate through NIT2 (MAR04114), which both releases hold.

- UniProt Q16773 (KYAT1; re-read by this pass through UniProt's REST service, saved `public/532eb6fa861f64be.txt`;
  CC BY 4.0): "3-phenylpyruvate + L-glutamine = 2-oxoglutaramate + L-phenylalanine" (EC 2.6.1.64). It confirms the
  product for glutamine transamination and, as the record says, does not list the methionine keto acid.
- Cooper 2004 (PMID 15016471, abstract, as the record quotes it): the enzyme is "present in most mammalian
  tissues, including brain" and one of its roles is "to close the methionine salvage pathway".
- Cooper et al. 2022 (PMID 36404951, Front Med; **full text read whole** through the PubMed connector, PMC9671947;
  licence sentence in the article's Europe PMC copy, saved `public/efee0173c6fa71a4.txt`: "This is an open-access
  article distributed under the terms of the Creative Commons Attribution License (CC BY)"): "The last step of the
  MSP is transamination of KMB to L-methionine. An important amine donor in this process is Gln", and the glutamine
  transaminase "catalyzes the transamination of Gln to alpha-ketoglutaramate (KGM)". This states the reaction for
  this substrate, and is from the laboratory of Cooper 2004, so it is **not an independent second source** for the
  substrate. The independent source (UniProt) supports the product and the enzyme class; the methionine keto acid as
  substrate rests on one laboratory.

**4. Confidence.** High that the reaction does not make glutamate. Moderate to high for KYAT1 with this substrate
(one laboratory, over decades). It would change only if a source showed a one-step route from glutamine to
glutamate by this enzyme, which the chemistry excludes.

**5. Moot or conditional.** Not moot; a changed reaction under No. 1, and the one that takes a transmitter edge
away, so the owner may want to see it singly.

**6. For the owner beyond confirming.** One observation, not a recommendation. Cooper et al. 2022 says the
methionine keto acid "is an excellent substrate of two mammalian Gln transaminases, namely GTK and L (GTL)", and
that these "are identical to enzymes other researchers have named kynurenine aminotransferase 1 (KAT1/KYAT1) and
kynurenine aminotransferase 3 (KAT3/KYAT3)". So upstream's rule (KYAT1 alone) may be short of KYAT3. UniProt Q6YP21
(KYAT3; same saved answer) gives glutamine transamination only "by similarity" and with glyoxylate as the acceptor,
and does not list this keto acid, so the addition has one laboratory behind it and no second source. If the owner
wants it, it is a `reaction_gene_rule` row to be drafted after a second source is read; it is not proposed here.

---

## No. 33. Item 21 transmitter and calcium record: C9, C10

**1. The question.** Section 12 (line 855): "MAR10107, MAR12993"

**2. Recommended answer.** **C9 (MAR10107): (i) adopt; nothing to restore.** **C10 (MAR12993): (i) adopt**, the form
with `2 H2O[r]` on the left.

**3. Reasoning and evidence.**

- C9. By name, bounds and gene rule the reaction is the same in both releases; only a participant's id moved when
  upstream merged duplicate metabolite ids (the record's section 13.6, read from the two model files). There is no
  step to decide. It follows the id merge of the hyocholic acid family (the record's sections 3.8 and 15), whose
  removals are other sheet questions and outside this pass.
- C10. Turning a glutathione conjugate into a cysteine conjugate and free glutamate and glycine takes two
  hydrolyses, so two waters. Hanna and Anders 2019 (PMID 31944156, Crit Rev Toxicol 49(10):819-929, a review;
  abstract only; licence not verified): the pathway runs "by the sequential action of the glutathione transferases,
  gamma-glutamyltransferases, dipeptidases, and cysteine S-conjugate N-acetyltransferase to yield glutathione
  S-conjugates, l-cysteinylglycine S-conjugates, l-cysteine S-conjugates, and mercapturic acids". One step removes
  glutamate and one removes glycine, each with one water when the products are the free amino acids, as this
  reaction writes them. The record had only the arithmetic; this is a source for the two steps. Water is a currency
  node, so nothing propagates differently, and the reaction runs only when the model is given paracetamol.

**4. Confidence.** High for both.

**5. Moot or conditional.** Not moot in form: both are changed reactions under No. 1, so each needs the owner's
word, though C9 changes nothing.

**6. For the owner beyond confirming.** Nothing to decide. One observation on C10 that is in both releases and is
not part of the change: the reaction is written in the ER with no gene, while the two enzymes of these steps are
usually described at the cell surface (general knowledge, not from a source read here). It is noted so that it is
not mistaken for something this answer checked.

---

## No. 34. Item 21 transmitter and calcium record: C11

**1. The question.** Section 12 (line 856): "MAR08671 (pendrin 1:1)"

**2. Recommended answer.** **(i)**: adopt 1 iodide per chloride, `chloride[e] + iodide[c] -> chloride[c] +
iodide[e]`, SLC26A4.

**3. Reasoning and evidence.** Both sources the record read give 1:1 and an electroneutral exchange, and nothing
read gives 2:1:

- Shcheynikov et al. 2008 (PMID 18565999, abstract, as the record quotes it; oocytes): "SLC26A4 functions as a
  coupled, electroneutral I(-)/Cl(-), I(-)/HCO(3)(-) and Cl(-)/HCO(3)(-) exchanger with 1: 1 stoichiometry".
- UniProt O43511, as the record quotes its saved row: "Mediates electroneutral chloride-bicarbonate, chloride-iodide
  and chloride-formate exchange with 1:1 stoichiometry" (CC BY 4.0).

The two may not be independent: UniProt's line may rest on the same paper, and its evidence codes were not checked
by this pass. So the ratio is counted here as one measurement with a curated source agreeing. The consequence the
record names is the right one physiologically: at 1:1 the exchange moves no net charge, so the reaction stops
telling the membrane potential something that was an artefact of the 2:1 form.

**4. Confidence.** High. It would change only on a measurement of a different ratio.

**5. Moot or conditional.** Not moot; a changed reaction under No. 1.

**6. For the owner beyond confirming.** Nothing.

---

## No. 35. Item 21 transmitter and calcium record: C12

**1. The question.** Section 12 (line 857): "MAR00035, MAR07029, MAR07092, MAR07093, MAR07097 (chloride + H+)".
Section 13.9 (lines 1042-1043): "*Options (C12, one answer for the five unless the owner splits them):*"

**2. Recommended answer.** **(i) adopt, for each of the five.** Each was looked at singly and none differs: in each,
"hydrochloride" (MAM02144) becomes chloride (MAM01442) and a proton, with genes unchanged.

**3. Reasoning and evidence.** These five follow from a ruling the owner has already made. Row 9.151 on
`origin/main` records "**Step (3), chloride, ruled 5 December 2026** (the owner: "I accept fix A for chloride" ...
v2.1.1 annotates MAM01442 as chloride ... and retires MAM02144, hydrogen chloride, into it, its five reactions now
writing chloride and H+". Hydrogen chloride in water is chloride and a proton, so the new form is also the true
one. On the pin the build already treats the two ids as one node (`ION_POOL_ALIASES`, the record's section 13.9), so
the chloride node receives nothing new. No option (ii) is proposed by the record, because restoring MAM02144 would
contradict the ruling; this pass agrees.

**4. Confidence.** High.

**5. Moot or conditional.** Close to moot: the 5 December ruling already covers the five, and this answer only
confirms that each follows from it. They are changed reactions under No. 1. **One of the five is conditional on
another question:** upstream's later pull request 1177, which is in no release, changes MAR00035 again ("consumes
chloride and H+" becomes "does not", the record's finding F5). Whether such later forms are put beside v2.1.1's is
question U1 (sheet No. 12), which is not among the questions put to this pass. If the owner answers U1 so that
1177's forms are read, MAR00035 is looked at again then; adopting v2.1.1's form now is what the pin decision names.

**6. For the owner beyond confirming.** Nothing beyond U1.

---

## No. 36. Item 21 transmitter and calcium record: C13, C14

**1. The question.** Section 12 (line 858): "MAR20209, MAR20210 (added: 2-hydroxyglutarate with 3 Na+)"

**2. Recommended answer.** **(i) for each**: adopt MAR20209 and MAR20210 as upstream gives them, `3 Na+[e] +
2-hydroxyglutarate[e] -> 3 Na+[c] + 2-hydroxyglutarate[c]` for the (S) and the (R) form, SLC13A3, with a note on
each that the substrate rests on one laboratory. No corrections row and no new engineering is needed.

**3. Reasoning and evidence.** The two halves of each reaction have different support, and this pass found a
measured basis for the half the record had only as UniProt's "probable".

- *That NaDC3 carries both forms*: one laboratory, two papers, as the record says. Hagos et al. 2008 (PMID
  18365245, abstract): "Oocytes expressing the human (h) sodium-dicarboxylate cotransporter (NaDC3) showed
  sodium-dependent inward currents mediated by GA, 3OHGA, L-, and D-2OHGA." Brauburger et al. 2011 (PMID 21264516,
  abstract): "D- and L-2OHGA, but not 3OHGA, showed affinities to NaDC3". Both forms are named in both papers, so
  C13 and C14 stand on the same evidence. Six PubMed searches for a second laboratory's measurement of
  2-hydroxyglutarate on this transporter returned these two papers or nothing.
- *The 3 Na+*: measured on the human transporter by another laboratory, for other substrates. Wang et al. 2000
  (PMID 10794676, Am J Physiol Cell Physiol 278(5):C1019-30; abstract; licence not verified): "The Na(+)-to-succinate
  stoichiometry is 3:1", and "Simultaneous measurements of succinate-evoked charge transfer and radiolabeled
  succinate uptake in hNaDC3-expressing oocytes indicate a charge-to-succinate ratio of 1:1 for the transport
  process, suggesting a Na(+)-to-succinate stoichiometry of 3:1." Huang et al. 2000 (PMID 10992006, abstract; the
  same laboratory as Wang 2000; licence not verified): "The transport process was electrogenic and the
  Na(+):N-acetylaspartate stoichiometry was 3:1." So three sodium ions with one divalent dicarboxylate is measured
  for this transporter. For 2-hydroxyglutarate itself the ratio was not measured; Hagos 2008's inward current shows
  the transport is electrogenic for it, which fits 3:1 and does not by itself prove it. Applying 3:1 to
  2-hydroxyglutarate is an inference from the transporter's other substrates.
- *In brain*: Huang et al. 2000, as above: "The functional expression of NaDC3 in the brain was demonstrated by in
  situ hybridization and reverse transcription-polymerase chain reaction ... in rat primary astrocyte cultures."

Option (ii), leaving the reactions out until a second laboratory is read, would omit a transport that one
laboratory measured directly by current and by affinity on the human protein, and would need a new corrections kind
or a deletion written into the build. Adopting with the limit stated is the closer to physiology and the simpler.

**4. Confidence.** Moderate: the substrate is one laboratory's; the sodium number is measured, for other
substrates. It would change if a second laboratory failed to see the transport, or if a measurement of charge per
2-hydroxyglutarate gave another ratio.

**5. Moot or conditional.** Not moot, but **the owner's answer to No. 1 does not name them**: these are added
reactions, and "group 1 and the changed reactions only" does not say whether the rebuild waits for a ruling on
them. Since (i) is what the build does with no row at all, a rebuild that did not wait would carry the recommended
form.

**6. For the owner beyond confirming.** Whether the rebuild waits for added reactions (C13, C14 and the merged
steps of Nos. 24 to 27), which the wording of the answer to No. 1 leaves open.

---

## Summary

| No. | label | recommended answer | confidence |
|---|---|---|---|
| 24 | M1 | The proposed SERCA node with the luminal proton countertransport (2 H+ from the lumen; 1 H+ per Ca2+ measured, Yu 1993) | high for the exchange, moderate for the count |
| 25 | M2 | Option (a), the currency sink as on `main`, if the Golgi pair is ruled (ii) or (iii) or is not yet ruled; option (b), the pool, if it is ruled (i). Keep 1 Ca2+ per ATP, noted as structural | high for the condition, moderate for the ratio |
| 26 | M3 | Option A: two release nodes by channel family, MAR20215 not imported | high |
| 27 | M4 | T1: TMCO1 on a leak node of its own, the mechanism dispute in its note; Wang 2016's full text is for the owner to open | moderate |
| 28 | C1 | (i) adopt the reversible form | high for direction; one paper, no second source found |
| 29 | C2-C5 | (i) for each of the four: one-way condensation | high for C3, C4, C5; moderate to high for C2 |
| 30 | C6 | (i) adopt PXMP2 on MAR03848, noted as one route of at least two; this reaction only | moderate |
| 31 | C7 | (i) adopt the protein-bound product | high |
| 32 | C8 | (i) adopt: 2-oxoglutaramate, KYAT1, no glutamate | high for the product, moderate to high for the substrate |
| 33 | C9, C10 | C9 (i) adopt, nothing changes; C10 (i) adopt the two waters | high |
| 34 | C11 | (i) adopt 1:1 | high |
| 35 | C12 | (i) adopt for each of the five, following the 5 December chloride ruling; MAR00035 again if U1 (No. 12) brings in pull request 1177 | high |
| 36 | C13, C14 | (i) adopt each, the substrate noted as one laboratory's; 3 Na+ is measured for succinate and N-acetylaspartate | moderate |

**Left for the owner beyond confirming:** whether the rebuild waits for the added reactions (Nos. 24 to 27 and 36),
which the answer to No. 1 does not name; the Golgi ruling (No. 72) that M2 follows; Wang et al. 2016 to open for M4
(`https://doi.org/10.1016/j.cell.2016.04.051`); and two things raised and not proposed (the two-store finding of
Chen-Engerer 2019 against the single 9.75 pool, and KYAT3 as a possible second gene for MAR08607).

**Sources quoted from PubMed carry their DOIs** in `C_item21_M_C.bib` (15 drafted entries for the sources new to
this pass) and in the records for the others.
