# fix round 1, part 1: text corrections to C_item21_M_C.md (all but the licence tags and the closing section)
import io
p='C_item21_M_C.md'
t=open(p,encoding='utf-8').read()
def span(start,end,new):
    global t
    assert t.count(start)==1,(t.count(start),start)
    i=t.index(start); j=t.index(end,i)+len(end)
    t=t[:i]+new+t[j:]
def rep(old,new):
    global t
    assert t.count(old)==1,(t.count(old),old)
    t=t.replace(old,new)

# ---- head: No. 1 bullet (finding: rebuild)
span('- No. 1, "1 group 1 and the changed reactions only": C1 to C12','owner\'s to say; it is raised once here and again in the two sections it touches most.',
'''- No. 1, "1 group 1 and the changed reactions only": C1 to C12 are changed reactions, so the rebuild waits for the
  owner's rulings on them. C13 and C14 (No. 36) are added reactions, and M1 to M4 (Nos. 24 to 27) concern added
  reactions too (MAR20212, MAR20214, MAR20215); the words of No. 1 name "the changed reactions" and not added ones.
  **What is already recorded on this** (row 9.151 of `docs/open_decisions.md`, read on `origin/main` at `cb96c447`
  on 8 December 2026; commit `e3eec057` of that day extended the row after these answers were first written):
  - from 7 December, of the transmitter and calcium changes of step (3): "the rebuild waits for the pass and for the
    owner's rulings on what it proposes (the owner, asked whether it waits for the pass alone or for their rulings
    too: "my rulings")";
  - from 8 December: "It still waits for the rulings on the label question, beta-alanine and the merged
    calcium-store steps M1 to M4 (sheet Nos. 10 to 12 and 24 to 27), under the 7 December words "my rulings", and
    not for those on MAR11311's remaining questions (Nos. 5 to 9) (the owner, asked: "Yes, as you read it")."

  So **for M1 to M4 the row records that the rebuild waits for the owner's rulings**; that is not open. **For C13
  and C14 the row's text names no added reaction.** Its status cell lists as "owed before the rebuild: Fable's
  answers to the transmitter and calcium record's questions on group 1, the changed reactions, the label,
  beta-alanine and the calcium-store steps (sheet Nos. 10 to 36), then the owner's rulings on them": the range
  includes No. 36 and the kinds listed do not name it. Whether the rebuild waits for a ruling on C13 and C14 is the
  owner's to say, with these recorded words beside the new ones; these answers do not decide it.''')

# ---- No. 24, minor 1
span('So "two or possibly three" has a measured value of two behind it.','is an inference from one pump family.',
'''So "two or possibly three" has a measured value of two behind it. Both papers studied the skeletal-muscle pump
(ATP2A1); no measurement of the ratio for ATP2A2 was read, and applying it to all three genes is an inference from
one pump family. ATP2A2 is the gene that matters most to the neuronal graph, by one laboratory's statements: Sepulveda
et al. 2009 (PMID 19793975; read whole in this correction round through the Consensus full-text tool by its DOI;
rights line "Copyright © 2009 Society for Neuroscience") used "the SERCA2b antibody, directed against the major
SERCA isoform in neural cells", and Baba-Aissa et al. 1998 (PMID 9642673, Mol Chem Neuropathol 33(3):199-208, a
review; abstract only): "In the brain, the organellar-type Ca2+ transport ATPases are almost exclusively
transcribed from the SERCA2 gene", with "SERCA3 and SERCA2a are coexpressed along with SERCA2b in the Purkinje
neurons, but are weakly expressed in the other brain regions if present at all". The two share authors (Wuytack,
Raeymaekers; Leuven), so they are one laboratory; Sharp et al. 1993's abstract (No. 26) speaks of "the major brain
intracellular Ca(2+)-pumping ATPase" without naming the isoform. No source from a second laboratory was read for
this point; nothing in the recommendation depends on it.''')
rep('''M1 falls away. MAR20212 is an added reaction, so the owner's answer to No. 1 does not say whether the rebuild waits
for it.''','''M1 falls away. MAR20212 is an added reaction, which the words of No. 1 do not name; row 9.151 on `origin/main`
(`cb96c447`) records that the rebuild waits for the owner's rulings on M1 to M4 (quoted at the head).''')
rep('''**6. For the owner beyond confirming.** Whether the rebuild waits for the merged nodes (see the note above). The
record's engineering finding F3 bears on that: v2.1.1 adds''','''**6. For the owner beyond confirming.** Nothing to decide beyond the ruling itself. Because the rebuild waits for
it (row 9.151, quoted at the head), the record's engineering finding F3 matters to the build: v2.1.1 adds''')

# ---- No. 25, minor 2
span('does and adds a node that states a store without the behaviour of one. That is the reasoning of decision 9.75 ("a','Golgi pool would be a sink with one edge"), and it still holds on the neuronal evidence:',
'''does and adds a node that states a store without the behaviour of one. That is the reasoning the code gives for
leaving the Golgi out of the stores of decision 9.75: a comment in
`mechanistic_pathway_learning/graph/reactome_import.py` (line 189 on `land-partD-1208`), as the record says, reads
"the graph holds its uptake pump (ATP2C1/2) and no release from it, so a Golgi pool would be a sink with one edge".
The words are the comment's; they are not in row 9.75 of `docs/open_decisions.md` on `origin/main`. The reasoning
still holds on the neuronal evidence:''')
rep('''Sepulveda et al. 2009 (PMID 19793975;
read in full by the Golgi pair record, its section 4.1)''','''Sepulveda et al. 2009 (PMID 19793975;
read in full by the Golgi pair record, its section 4.1, and again whole in this correction round through the
Consensus full-text tool; rights line "Copyright © 2009 Society for Neuroscience", no licence type held by the
PubMed connector's copyright tool)''')
rep('''the shared steps being confirmed as read (No. 78). Not touched by Nos. 1 to 4, except that MAR20214 is an added
reaction and so is not named by the answer to No. 1.''','''the shared steps being confirmed as read (No. 78). Not touched by Nos. 1 to 4, except that MAR20214 is an added
reaction, which the words of No. 1 do not name; row 9.151 on `origin/main` (`cb96c447`) records that the rebuild
waits for the owner's rulings on M1 to M4 (quoted at the head).''')

# ---- No. 26, minors 3 and 4
rep('''The two channel families are opened by different signals, sit in different neurons
and in different parts of a neuron, and in at least one central neuron draw on stores that behave as two.''',
'''The two channel families are opened by different signals, are enriched in different
cell populations and in different parts of a neuron (while both occur in many neurons), and in at least one central
neuron draw on stores that behave as two.''')
rep('''hippocampus reveals RyR in axons, dendritic spines, and dendritic shafts near dendritic spines while IP3R is
  primarily identified in dendritic shafts and cell bodies."''','''hippocampus reveals RyR in axons, dendritic spines, and dendritic shafts near dendritic spines while IP3R is
  primarily identified in dendritic shafts and cell bodies." These are the abstract's examples of difference; its
  general statement is weaker and belongs beside them: "IP3R and RyR occur in overlapping populations of neurons in
  widespread areas of the brain, but labeling is distinct in a number of areas", and it closes "These results
  suggest that the IP3- and ryanodine-sensitive Ca2+ pools have largely distinct roles in controlling intracellular
  Ca2+ levels, though in some sites they may interact to varying degrees." So the two families are found together
  in many neurons; what differs is where each is enriched and where in the cell it sits.''')
rep('''IP3, there is a distinct pool that is responsible for Ca(2+)-triggered Ca2+ release and is blocked by ryanodine or
  dantrolene."''','''IP3, there is a distinct pool that is responsible for Ca(2+)-triggered Ca2+ release and is blocked by ryanodine or
  dantrolene." This sits beside a sentence of Chen-Engerer 2019, which writes that ryanodine-sensitive stores
  functionally separate from IP3-sensitive ones "have been previously reported in non-neuronal cells22,23 but not in
  central neurons8" (22, 23 and 8 are its reference numbers): Abdul-Ghani 1996's "distinct pool" in dentate granule
  neurons reads as such a report, 23 years earlier and by pharmacology. The two are not reconciled here (Chen-Engerer's
  reference 8 was not read). It bears on the observation in part 6 and not on option A.''')
rep('''experiments in cerebellar Purkinje", followed by its reference 4) and that the separation is "unexpected in view of the evidence that the ER
forms a continuous network in neurons", and a commentary asks whether both stores are in the ER at all (Peng and
Petersen 2019, PMID 31623868, abstract). It is one laboratory in one cell type.''','''experiments in cerebellar Purkinje", followed by its reference 4) and that the separation is "unexpected in view of the evidence that the ER
forms a continuous network in neurons", and a commentary asks whether both stores are in the ER at all (Peng and
Petersen 2019, PMID 31623868, abstract). It is one laboratory in one cell type, with Abdul-Ghani 1996's "distinct
pool" in dentate granule neurons beside it and Sharp 1993's "may interact to varying degrees" against reading the
separation as general.''')
rep('''M4's option T2 is possible only under option B, so choosing A removes T2. MAR20215 is an
added reaction, not named by the answer to No. 1.''','''M4's option T2 is possible only under option B, so choosing A removes T2. MAR20215 is an
added reaction, which the words of No. 1 do not name; row 9.151 on `origin/main` (`cb96c447`) records that the
rebuild waits for the owner's rulings on M1 to M4 (quoted at the head).''')

# ---- No. 27 (B1): parts 2 to 6 rewritten
span('**2. Recommended answer.** **(T1)**: a node of its own, "ER calcium leak through TMCO1"','and the owner may prefer T3 until the full\ntext is read.',
'''**2. Recommended answer.** **(T1), by a narrow margin over (T3)**: a node of its own, "ER calcium leak through
TMCO1", `Ca2+[ER store] -> Ca2+[c]`, gene TMCO1, with no IP3 edge and no cytosolic-calcium gating edge, and with the
dispute over the mechanism written in the node's evidence note in the words of both sides. (T2) is ruled out by the
recommendation of option A for M3, and would be wrong under option B as well. The margin between T1 and T3 is small
enough that the owner should read part 3 as a weighing and not as a settled case.

**3. Reasoning and evidence.** Two things have to be kept apart: the *effect* of losing TMCO1 on the ER store, and
the *mechanism* of that effect. The sources agree on the first and disagree on the second.

*The effect: with TMCO1 lost or lowered, the ER store holds more calcium.*

- The channel's describers: Wang et al. 2016 (PMID 27212239, Cell 165(6):1454-1466; **abstract only**, re-read
  through the PubMed connector in this correction round; no PMC copy): TMCO1 "actively prevents Ca(2+) stores from
  overfilling", and "TMCO1 knockout mice reproduce the main clinical features of human cerebrofaciothoracic (CFT)
  dysplasia spectrum, a developmental disorder linked to TMCO1 dysfunction, and exhibit severe mishandling of ER
  Ca(2+) in cells." Its MeSH terms include "Intellectual Disability" and "Ataxia", and its cell lines are COS,
  HEK293 and HeLa.
- An independent laboratory: Bong et al. 2024 (PMID 39353922, full text read by the record, section 5.6, and its
  saved copy re-opened here, `cb7376a6b3ed00e1.txt`; CC BY 4.0 by the sentence the record quotes; breast cancer
  cells): "TMCO1 silencing also increased the endoplasmic reticulum Ca2+ levels with CPA treatment (Fig. 2D-F)",
  and, of release driven through a receptor, the sentence whole: "TMCO1 silencing did not significantly increase
  peak Ca2+ levels after ATP-mediated Ca2+ store release (Fig. 2G-J) but did increase both the area under curve and
  recovery rate (Fig. 2K, L)." So the receptor-driven release was **not** unchanged: its peak was, and the total
  released rose. That fits a fuller store. It does not show TMCO1 to be a step apart from the IP3 receptors, and it
  does not show by what mechanism the store is fuller. (The first version of this answer quoted only the first half
  of the sentence and drew "the receptor-driven release is unchanged" from it; that was wrong and is withdrawn.)

*The mechanism: a channel, or an indirect effect of the protein's other role.*

- For a channel: Wang 2016's abstract again: "TMCO1 undergoes reversible homotetramerization in response to ER
  Ca(2+) overloading and disassembly upon Ca(2+) depletion and forms a Ca(2+)-selective ion channel on giant
  liposomes." The liposome experiment is a direct observation of a channel, by one laboratory, read here only as an
  abstract. UniProt Q9UM00 carries it with that paper as its only citation: "In response to endoplasmic reticulum
  (ER) Ca2(+) overloading, assembles into a homotetramer, forming a functional calcium-selective channel
  facilitating Ca2(+) release (PubMed:27212239)" (saved `C_verify1_pages/6a4f2e744a6f724b.txt`; CC BY 4.0).
- Against it, from a laboratory independent of Wang's: McGilvray et al. 2020 (PMID 32820719, eLife; full text read
  by the record, saved copy re-opened here, `56c9243f3a7cb4e6.txt`), which found TMCO1 in a translocon that inserts
  multi-pass membrane proteins, writes: "Cells lacking TMCO1 show defects in Ca2+ handling, which has led to the
  proposal that TMCO1 functions as a Ca2+-channel (Wang et al., 2016). Our data reconcile these different
  observations, which likely result from biogenesis defects in hundreds of different multi-pass proteins." That is
  the authors' own position: the calcium defects likely follow from the translocon role and not from a channel. It
  is an inference in a structural paper. That paper measures no calcium, so it asserts the indirect route and does
  not show it; equally, it does not test or refute the liposome experiment. UniProt carries both functions, each
  with experimental evidence codes. (The first version of this answer quoted only the first of the two sentences,
  closed it before its citation, and glossed it "could be indirect"; the second sentence is the one that matters
  and is now quoted.)

*The brain.*

- Human genetics (abstracts read by this pass): loss of TMCO1 causes "a multiple congenital anomaly and
  intellectual disability syndrome" (Alanay et al. 2014, PMID 24194475), with epilepsy "as a characteristic feature
  of this syndrome" in a later family (Sharkia et al. 2019, PMID 31102500). So the gene matters to the human brain.
  These papers do not show by what mechanism, and a defect in the making of many membrane proteins would explain a
  developmental syndrome as well as a channel would.
- Expression: UniProt Q9UM00's tissue line, which the record sets against T1: "Widely expressed in adult and fetal
  tissues, with higher levels in thymus, prostate, testis and small intestine and lower levels in brain, placenta,
  lung and kidney (PubMed:10393320, PubMed:20018682)". Lower, not absent; the graph's expression flag decides
  whether the gene is carried at all.
- No source read measures store calcium in a neuron with TMCO1 changed: this pass's PubMed search (TMCO1 with
  neuron, brain or astrocyte; 13 records, all read as abstracts) found none, and the one neuronal experiment the
  record found is a null on neurite length (Yang et al. 2022).

*Why T2 is wrong.* The case rests on gating, which is the record's own ground (its lines 487-488: "By the sources,
TMCO1 opens on ER luminal calcium overload, not on IP3 and not on cytosolic calcium. So it is neither of Reactome's
two release steps."), and not on Bong 2024. By Wang 2016's abstract and UniProt's line, what opens TMCO1 is the
store's own content. Inside an IP3-receptor or ryanodine-receptor node it would inherit a gating it does not have.
This holds if TMCO1 is a channel; if McGilvray's reading is right it is not a release step at all, and T2 is wrong
for that reason instead.

*T1 against T3.* What each states and what each risks:

- T1 states the effect both functional sources report (TMCO1 lowered, store fuller), and with the right sign under
  either mechanism: on the node, less TMCO1 means less leak and a fuller store. What it also states is a calcium
  flux carried by TMCO1 itself. If McGilvray 2020's reading is right, that flux does not exist as written, and the
  node gives the right sign of the gene's effect for the wrong reason. The form otherwise fits the channel sources:
  a leak that grows with the store's content, which the store pool's mass action supplies, though the sources
  describe a threshold ("in response to ER Ca(2+) overloading") and a mass-action edge is graded.
- T3 states nothing. It omits an effect two laboratories measured in cells and a gene whose loss harms the human
  brain. It is the choice if a reaction node should stand only on a mechanism that an independent laboratory
  supports or that was seen in a neuron: neither holds here. The channel is one laboratory's, at the abstract
  level; the one independent laboratory that addresses the mechanism doubts it; expression in brain is on the low
  side; and no neuronal measurement exists.

The recommendation stays T1 for this reason: the dispute is over mechanism, the graph's use of the node is the
direction of a gene's effect on the store, both functional sources agree on that direction, and the one direct
experiment on mechanism (the liposome channel) is contradicted by an inference and not by a measurement. Leaving
the gene out for want of an independent replication would ask of this step what the graph does not ask of its other
single-gene steps. But the weighing is close, and it is closer than the first version of this answer said, because
that version did not put McGilvray's own sentence in front of the owner. The Golgi pair was held to a standard of
its own question (a store with a way in and a way out in neurons); this case is decided on its own evidence, as the
record says of the hold-out for MAR01389.

A form that would state exactly what the sources agree on (TMCO1 lowers the store's content, mechanism open) is a
signed edge from the gene to the store with no flux. The record does not offer it, and it is not proposed here; it
is named so that the owner knows neither T1 nor T3 says precisely "effect known, mechanism disputed".

**4. Confidence.** Low to moderate for T1 over T3, the lowest of the thirteen; high that T2 is wrong. One of the
conditions under which the first version said T1 would give way to T3 ("if a study showed the calcium effect to
follow from the translocon role") is asserted, though not shown, by McGilvray 2020. T1 would give way to T3 if a
study measured the calcium effect and traced it to the translocon role (for example a TMCO1 variant that keeps the
translocon and loses the channel, or the reverse), if Wang 2016's full text showed the store overfilling or the
channel recording to be weaker than its abstract says, or if a neuronal measurement found the store unchanged
without TMCO1. It would be strengthened by an independent recording of the channel, or by any measurement of store
calcium in a neuron or astrocyte lacking TMCO1.

**5. Moot or conditional.** Not moot. T2 depends on M3 (possible only under its option B). The whole question rests
on the owner's words of 8 December 2026 on the shared steps being confirmed as read (No. 78). MAR20215 is an added
reaction, which the words of No. 1 do not name; row 9.151 on `origin/main` (`cb96c447`) records that the rebuild
waits for the owner's rulings on M1 to M4 (quoted at the head).

**6. For the owner beyond confirming.** Two things.

- **The choice between T1 and T3 is closer than a confirmation.** If the owner holds that a reaction node must
  state a mechanism an independent laboratory supports, the answer is T3, with the exclusion recorded as a stated
  departure from upstream, as the record words it.
- **A page only the owner can open:** Wang et al. 2016, `https://doi.org/10.1016/j.cell.2016.04.051` (the
  publisher's page refused the reader by its robots file on 8 December 2026, as the record's section 18 states, and
  the refusal is respected). What to look for: the size of the store overfilling in the knockout cells, in which
  cells it was measured, whether any was a neuron, and how the liposome channel was recorded. T1 as recommended
  rests on that paper's abstract for the mechanism, and on it and Bong 2024 for the effect.''')

# ---- No. 28, minor 5
span('**A second source was looked for and not found.**','answer rests on one paper on the pore, on upstream, and on the size of the molecule.',
'''- Paine, Moore and Horowitz 1975 (PMID 1117994, Nature 254(5496):109-114; abstract only, three sentences, read
  whole; another laboratory, species and method than Timney 2016: tritiated dextrans in amphibian oocytes): "The
  envelope is a sieve, restricting molecular movement between the cytoplasm and nucleus. The patent radius of its
  pores is about 45å." A solute of 103 Da is far smaller than that opening (its size against 45 Å is general
  chemistry, not from a source read here).

**The second source.** The first version of this answer said that a second source was looked for and not found,
after four PubMed searches (the wordings are in the first progress log). The verification found one with a fifth
search (author Paine PL with "nuclear envelope permeability"), and it is the paper above, re-read here. So the pore
as a sieve open to small solutes has two independent sources, a measurement in yeast and one in amphibian oocytes.
As the record says, no source read measures GABA in a nucleus: the answer rests on two papers on the pore, on
upstream, and on the size of the molecule.''')
rep('''**4. Confidence.** High for the direction (reversible over one-way), on thin evidence specific to GABA. It would
change only if a source showed a barrier to small solutes at the nuclear envelope, which would contradict the one
paper read.''','''**4. Confidence.** High for the direction (reversible over one-way); nothing read is specific to GABA. It would
change only if a source showed a barrier to small solutes at the nuclear envelope, which would contradict the two
papers read.''')

# ---- No. 30, minor 10
span('  the laboratory of Rokka 2009, and UniProt Q9NR77\'s line','  no independent second source was found.',
'''  the laboratory of Rokka 2009, and UniProt Q9NR77's line ("may contribute to the unspecific permeability of the
  peroxisomal membrane") rests on the same work. **So every measurement of PXMP2 as a pore traces to one
  laboratory** (Oulu).
- *The search for a source independent of that laboratory.* The first version said none "was found" without
  naming a search. Run in this correction round, PubMed connector, 8 December 2026: `PXMP2 OR "Pxmp2" OR "PMP22
  peroxisomal"` (57 records; the first 40 identifiers returned, nine read as abstracts, chosen by title) and
  `peroxisomal membrane permeability solutes channel review NOT Antonenkov[Author]` (2 records, both read). No
  second laboratory's measurement of PXMP2's channel was found. Two independent papers bear on it:
  - Charton, Plett and Linka 2019 (PMID 30761734, J Integr Plant Biol 61(7):817-835, a review from Duesseldorf;
    abstract only), an independent reading of the field and not a measurement: "Smaller solutes with molecular
    masses below 300-400 Da, like the organic acids malate, oxaloacetate, and 2-oxoglutarate, are shuttled via
    non-selective channels across the peroxisomal membrane."
  - Singh et al. 2020 (PMID 31692262, FEBS J 287(9):1742-1757, Groningen; abstract only), on the yeast member of
    the PXMP2 family, Pex37: "Introduction of human PXMP2 in H. polymorpha pex37 cells partially restored the
    peroxisomal phenotype, indicating that PXMP2 represents a functional homologue of Pex37", where that phenotype
    is one of peroxisome fission and segregation, and the cells without Pex37 "did not show aberrant growth on any
    of the tested carbon and nitrogen sources that are metabolized by peroxisomal enzymes, suggesting that Pex37
    may not fulfill an essential function in transport of these substrates or compounds required for their
    metabolism across the peroxisomal membrane." So an independent laboratory gives the family a second role and
    finds its yeast member not essential for solute passage. That agrees with "one route of at least two" and
    cautions against reading PXMP2 as the gate for glycine; it does not test the mammalian channel.''')
rep('''**4. Confidence.** Moderate. The answer would change to a wider gene rule''','''**4. Confidence.** Moderate, and no higher: the channel is one laboratory's measurement, and the one independent
experimental paper found (on the yeast homologue) points to another role. The answer would change to a wider gene rule''')

# ---- No. 32, minor 6
span('  MSP is transamination of KMB to L-methionine. An important amine donor in this process is Gln", and the glutamine','  this substrate, and is from the laboratory of Cooper 2004, so it is **not an independent second source** for the',
'''  MSP is transamination of KMB to L-methionine. An important amine donor in this process is Gln", and, of the
  enzyme class, "Meister et al. showed that rat liver possesses a Gln transaminase (GT) that catalyzes the
  transamination of Gln to α–ketoglutaramate (KGM) in the presence of an α-keto acid acceptor". The second sentence
  is said of a rat liver glutamine transaminase and not of KYAT1 by name; the paper identifies its glutamine
  transaminases with KYAT1 and KYAT3 in the sentence quoted in part 6. Together these state the reaction for
  this substrate. The paper is from the laboratory of Cooper 2004, so it is **not an independent second source** for the''')
span('(KYAT3; same saved answer) gives glutamine transamination only "by similarity" and with glyoxylate as the acceptor,','and does not list this keto acid,',
'''(KYAT3; same saved answer) names glutamine as an amino donor only in a line carrying the evidence tag
`ECO:0000250|UniProtKB:Q71RI9`, which marks it as inferred from another entry and not measured on the human
protein, and with glyoxylate as the acceptor: "Has transaminase activity towards L-kynurenine, tryptophan,
phenylalanine, serine, cysteine, methionine, histidine, glutamine and asparagine with glyoxylate as an amino group
acceptor (in vitro)". It does not list this keto acid,''')

# ---- No. 34, minor 7
span('The two may not be independent: UniProt\'s line may rest on the same paper','by this pass. So the ratio is counted here as one measurement with a curated source agreeing.',
'''The two are independent by citation. UniProt's sentence ends "(PubMed:10644529, PubMed:15155570, PubMed:24051746,
PubMed:35601831)" (the row saved by the verification, `C_verify1_pages/91965fd4805a89aa.txt`, re-opened here), and
Shcheynikov 2008 (PMID 18565999) is not among the four. So the ratio has **two independent sources**: one
measurement read as an abstract, and a curated line resting on four other papers. Which of the four carries the 1:1
was not read; the record says of one of them, Yoshida et al. 2004 (PMID 15155570), that its abstract "shows the
exchange and gives no ratio". (The first version left the independence open and counted one measurement.)''')

# ---- No. 36, minor 8
span('- *That NaDC3 carries both forms*: one laboratory, two papers, as the record says.','- *In brain*: Huang et al. 2000, as above: "The functional expression of NaDC3 in the brain was demonstrated by in\n  situ hybridization and reverse transcription-polymerase chain reaction ... in rat primary astrocyte cultures."',
'''- *That NaDC3 carries both forms*: one laboratory, two papers, as the record says. Hagos et al. 2008 (PMID
  18365245, abstract, in PubMed's rendering of the prefixes, which stands for "L-, and D-2OHGA"): "Oocytes expressing
  the human (h) sodium-dicarboxylate cotransporter (NaDC3) showed sodium-dependent inward currents mediated by GA,
  3OHGA, L: -, and D: -2OHGA." Brauburger et al. 2011 (PMID 21264516, abstract; CC BY-NC 4.0 by the PubMed
  connector's copyright tool, source PMC): "D- and L-2OHGA, but not 3OHGA, showed affinities to NaDC3". Both forms
  are named in both papers, so C13 and C14 stand on the same evidence. Six PubMed searches for a second
  laboratory's measurement of 2-hydroxyglutarate on this transporter returned these two papers or nothing.
- *The 3 Na+*: measured on the human transporter, for other substrates, by one laboratory that is not Hagos's.
  Wang et al. 2000 (PMID 10794676, Am J Physiol Cell Physiol 278(5):C1019-30; abstract): "The Na(+)-to-succinate
  stoichiometry is 3:1", and "Simultaneous measurements of succinate-evoked charge transfer and radiolabeled
  succinate uptake in hNaDC3-expressing oocytes indicate a charge-to-succinate ratio of 1:1 for the transport
  process, suggesting a Na(+)-to-succinate stoichiometry of 3:1." Huang et al. 2000 (PMID 10992006, abstract; the
  same laboratory as Wang 2000): "The transport process was electrogenic and the Na(+):N-acetylaspartate
  stoichiometry was 3:1." **These two papers are not a source beside UniProt's line; they are its basis.** UniProt
  Q8WWT9 reads "Transports the dicarboxylate into the cell with a probable stoichiometry of 3 Na(+) for 1 divalent
  dicarboxylate, rendering the process electrogenic (PubMed:10794676, PubMed:10992006)" (saved
  `C_verify1_pages/91965fd4805a89aa.txt`, re-opened here). So what this pass added to the record's "probable" is
  the measurements behind it, read as abstracts: one laboratory, two substrates. The first version presented them
  as if they stood beside UniProt; they do not. For 2-hydroxyglutarate itself the ratio was not measured; Hagos
  2008's inward current shows the transport is electrogenic for it, which fits 3:1 and does not by itself prove it.
  Applying 3:1 to 2-hydroxyglutarate is an inference from the transporter's other substrates. The closest of those
  is glutarate, the parent compound, which UniProt also writes at three sodium ions, citing two further papers not
  read by this pass: "glutarate(out) + 3 Na(+)(out) = glutarate(in) + 3 Na(+)(in)" (RHEA:71955; evidence PubMed
  15561973 and 17356845).
- *In brain*: Huang et al. 2000, in two sentences that are quoted apart here because the first version joined them
  by an ellipsis so that the hybridization read as done in astrocyte cultures: "The functional expression of NaDC3
  in the brain was demonstrated by in situ hybridization and reverse transcription-polymerase chain reaction as well
  as by isolation of a full-length functional NaDC3 from a rat brain cDNA library." And, separately: "In addition,
  the expression of a Na(+)-coupled high-affinity dicarboxylate transporter and the interaction of the transporter
  with N-acetylaspartate were demonstrable in rat primary astrocyte cultures."''')
rep('''**4. Confidence.** Moderate: the substrate is one laboratory's; the sodium number is measured, for other
substrates.''','''**4. Confidence.** Moderate: the substrate is one laboratory's; the sodium number is measured by one other
laboratory, for other substrates, and is the basis of UniProt's "probable".''')
span('**5. Moot or conditional.** Not moot, but **the owner\'s answer to No. 1 does not name them**','which the wording of the answer to No. 1 leaves open.',
'''**5. Moot or conditional.** Not moot, but **the words of No. 1 do not name them**: these are added reactions, and
"group 1 and the changed reactions only" does not say whether the rebuild waits for a ruling on them. Row 9.151 on
`origin/main` (`cb96c447`) holds recorded words that bear on it, quoted at the head: the 7 December "my rulings" on
"what it proposes", the 8 December sentence that names M1 to M4 and not C13 or C14, and a status cell whose range
"(sheet Nos. 10 to 36)" includes this question. Since (i) is what the build does with no row at all, a rebuild that
did not wait would carry the recommended form.

**6. For the owner beyond confirming.** Whether the rebuild waits for a ruling on these two added reactions, read
with the recorded words above. (For the merged steps of Nos. 24 to 27 the row now records that it waits.)''')

# ---- Summary
rep('| 27 | M4 | T1: TMCO1 on a leak node of its own, the mechanism dispute in its note; Wang 2016\'s full text is for the owner to open | moderate |',
'| 27 | M4 | T1 by a narrow margin over T3: TMCO1 on a leak node of its own, the mechanism dispute (channel, Wang 2016; indirect through the translocon role, McGilvray 2020) in its note; T2 wrong; Wang 2016\'s full text is for the owner to open | low to moderate for T1 over T3; high that T2 is wrong |')
rep('| 28 | C1 | (i) adopt the reversible form | high for direction; one paper, no second source found |',
'| 28 | C1 | (i) adopt the reversible form | high for direction; two independent papers on the pore, none on GABA |')
rep('| 30 | C6 | (i) adopt PXMP2 on MAR03848, noted as one route of at least two; this reaction only | moderate |',
'| 30 | C6 | (i) adopt PXMP2 on MAR03848, noted as one route of at least two; this reaction only | moderate; the channel is one laboratory\'s |')
rep('| 34 | C11 | (i) adopt 1:1 | high |','| 34 | C11 | (i) adopt 1:1 | high; two independent sources |')
rep('| 36 | C13, C14 | (i) adopt each, the substrate noted as one laboratory\'s; 3 Na+ is measured for succinate and N-acetylaspartate | moderate |',
'| 36 | C13, C14 | (i) adopt each, the substrate noted as one laboratory\'s; 3 Na+ is measured by one other laboratory for succinate and N-acetylaspartate (the basis of UniProt\'s "probable") | moderate |')
span('**Left for the owner beyond confirming:** whether the rebuild waits for the added reactions','Chen-Engerer 2019 against the single 9.75 pool, and KYAT3 as a possible second gene for MAR08607).',
'''**Left for the owner beyond confirming:** whether the rebuild waits for a ruling on the two added reactions of No.
36 (for M1 to M4, Nos. 24 to 27, row 9.151 on `origin/main` now records that it waits; the recorded words are
quoted at the head); the Golgi ruling (No. 72) that M2 follows; for M4, the choice between T1 and T3, which is
close, and Wang et al. 2016 to open (`https://doi.org/10.1016/j.cell.2016.04.051`); and two things raised and not
proposed (the two-store finding of Chen-Engerer 2019 against the single 9.75 pool, and KYAT3 as a possible second
gene for MAR08607).''')
open(p,'w',encoding='utf-8').write(t)
print('written',len(t))
