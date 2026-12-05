<!-- A record: corrected by a dated addition, not by an edit. -->

# Receptor-number plasticity: the design pass of exploration item 12 (decision 9.118)

Research pass of 5 December 2026, on Fable (`claude-fable-5-2`), **in three passes, because the model fell back
twice.** The first pass wrote through the start of section 2.4 and stopped at about 17:08 UTC when its model
changed from Fable to Opus; the second wrote sections 2.4 to 2.7 and stopped at about 19:15 UTC on the same
fallback; the third wrote sections 3 to 12 and corrected the header and sections 0 to 2.3 against the finished
body. **Nothing in this record was written on Opus.** What was written on Opus is the two stop notes in the
progress log (its steps 9 and 16), the two commits that saved the work at each stop, and the stopped passes'
hand-back reports, which the later passes treated as leads to check against the log and not as findings. A safety
classifier also stopped one turn in the second pass and one in the third; neither is a fallback and nothing was
lost. Read against the worktree's `main` at `665c34b0`.

**This record rules nothing and changes no code, rule or registered document.** The design is the owner's (row
9.118 of `docs/open_decisions.md`); what follows is what is measured, three candidate designs with what each needs
and costs, and a recommendation. Its progress log is `receptor_plasticity_design_2026-12-05.progress.md` beside it,
and the pages it read are saved in `data/raw/public_pages/receptor_plasticity_2026-12-05/` of the main checkout
(not committed), each with its address, time and SHA-256.

**Wording.** "Compound", "medication" or "treatment" is used in place of the word the 5 December 2026 wording rule
avoids. The word is kept only inside quotations, titles, file names, identifiers and field names.

**What was and was not measured.** No built graph and no `data/processed` directory exists on this container, so
**nothing here is measured on any graph**; section 8 says what a graph measurement would decide. One count was taken,
not on a graph: the SIDER 4.1 terms that name a time course, split by the receptor class a compound enters at
(section 6.2). The sums in sections 2.7, 3, 4 and 7 are arithmetic on published numbers
(`receptor_plasticity_design_2026-12-05_product_and_gate_arithmetic.py`, output beside it) and are marked as this
pass's own.

**Its companion.** The item 11 pass finished the same day and its record is on `main`
(`docs/records/2026-12/chronic_exposure_design_2026-12-05.md`). It recommends *plateau readings*: each compound read
on up to three families of steady states, *acute* (the slow adaptive relations held at rest), *adapted* (the
registered readout) and *lowered* (the slow states held at their adapted values while the exposure is stepped back
down). Those readings need an adaptive process to read, and it leaves that process to this pass. This record builds
on it and does not repeat its sections on time, on the reading-point costs or on the accounts of tardive
dyskinesia; section 10 lists the eight points where the two differ.

---

## 0. The answer in brief

1. **Receptor number does change under sustained exposure, by tens of per cent, within days to about two weeks, and
   it reverses on the same scale.** Striatal D2 binding rises 20 to 40 per cent under sustained antagonism in rat, cat
   and man (one rat study reports far more); cortical beta-adrenoceptors fall 35 to 40 per cent under desipramine
   within 5 to 7 days and return within 7; brain mu and delta opioid receptors rise 1.4- to 1.9-fold by day 8 of
   naltrexone and return in 6 days; cortical 5-HT2A binding falls about 10 per cent in young patients after 6 weeks
   of paroxetine. The D2 receptor's turnover, measured in two laboratories, has a half-life of 5.6 to 5.9 days.
   Section 2 gives each with species, method and region.
2. **The sign is not always the homeostatic one, so no default sign is safe.** D2, beta-adrenoceptors and mu/delta
   opioid receptors move against the change in their signalling. Three of the cases read do not: 5-HT2A falls under
   antagonists as well as agonists; nicotinic binding is higher in users of the agonist nicotine; and the serotonin
   transporter is lost under its own inhibitors. The number of the benzodiazepine site and of the adenosine A1
   receptor is disputed between laboratories.
3. **What drives the change is the receptor's signalling, not a compound sitting on it, where the two were
   separated, which is at two receptors.** Desipramine lowers beta-adrenoceptors it does not bind, and not after
   the noradrenergic terminals are removed; depleting dopamine, or removing its terminals, raises D2 number, and
   the rise comes through production with the loss rate unchanged. (The first pass also cited aripiprazole against
   haloperidol for this; that study did not measure occupancy and is used for its ordering only, 3.3.) So for these
   receptors the adaptive state has to be driven by the propagated field, which rules out an adaptation term at
   entry as the general form. It is the natural form for the cases where binding itself is held to drive the
   change (5-HT2A; the transporters).
4. **Number times signalling is a product, and neither an added edge nor a row gain is that product.** A receptor
   population that is 80 per cent blocked and 35 per cent larger signals at 0.27 of rest, not at 0.55: more
   receptors that are nearly all blocked restore 9 per cent of the blockade. The graph's receptor nodes take the
   product as a sum to first order, which is five times too generous there. A gain on the rows into the node
   errs the other way and gives no rebound at all after stopping. The product is the two together (3.1, 4.3). All
   of this is under the fractional reading of the state that 37f (2)'s floor at -1 implies; in logarithms, which
   the item 11 record uses, the product is the sum, and which holds is a question for the owner (4.4).
5. **Recommendation (section 9): a receptor-amount node, driven by a curated slow edge from the receptor's own
   propagated activity, acting on the receptor as the product.** On the linear encoder as built that is a two-pass
   gate with the amount read from the acute solve; under 37f the amount can be a state inside the solve. Edges now
   for two receptors, D2 and the beta-adrenoceptors, the only ones with a sourced homeostatic sign and the drive
   separated from binding; one exponent, learned inside D2's measured bounds (0.11 to 0.21).
6. **The default for a node with no measurement: no adaptive edge, the amount at rest, the target listed as
   unmeasured** (5.3). A homeostatic default would assert a direction that 3 of the 8 receptor classes read here
   contradict, and an absent edge errs in the one direction amendment item 40 (3) already registers.
7. **The limits to say out loud.** (i) Number is a small part of the adaptation: under the product it restores 5 to
   10 per cent of an 80 per cent blockade, so the adapted reading will differ little from the acute one, and what
   the design adds is almost wholly the lowered reading. D2 receptors also shift affinity state (one laboratory),
   and at GABA_A the best-supported change is of coupling, not number. (ii) With number alone, D2 signalling is
   above rest only below a blockade of 17 to 29 per cent: the design speaks to stopping a compound, not to reducing
   it. (iii) It is not a model of tardive dyskinesia: number rises within one to two weeks where the disorder takes
   months, and in the one human post-mortem series read, binding did not differ between patients with and without
   movement disorders. (iv) No label the project holds tests it with power; the withdrawal state is measured
   directly for four receptor classes, and those measurements are the test (section 6). (v) The rise was measured
   against its drive for one receptor in one study. (vi) Whether a compound's entry node and the node its
   transmitter acts on are one state in the built graph is not known here, and nothing attaches until it is
   (section 8, measurement 1).

---

## 1. What the design has to fit, as it now stands

Item 12 was written on 7 November 2026. The item 11 record's section 1 gives what changed since; four points bear on
this pass directly.

- **The state is a deviation from rest with a floor at -1** (amendment item 37f (2): "a floor at -1 for every node,
  activity not being able to fall below zero"; row 9.81, the review's point (v): "Under the fractional reading a
  floor at -1 needs no base state"). So a fully blocked receptor is at -1, and section 4 works in that reading.
- **A receptor node has a headroom** (37f (3), 37g): D2 is "a headroom of 8.1 with bounds 3.8 and 11.5 from the
  pooled human depletion studies". A change in receptor number changes that ceiling.
- **The readout is a set of steady states with a hard maximum** (item 40), and item 40 (3) already registers the gap
  this item fills: "Chronic adaptation (receptor up- or down-regulation over weeks) is represented only where the
  graph holds its edges."
- **Receptor adaptation is case 4 of `docs/nonlinearity_inventory.md`**: "Not represented in code or documents; the
  labels are largely chronic-dosing"; "A state-dependent gain, so a product of two states". The Fable design review
  recorded in row 9.81 on 4 November 2026 names the device for that shape: "a two-pass gate (the gate read from a
  settled first pass and held fixed in a second, each pass a contraction)".

**What the graph holds today, read from code and from earlier records, not from a graph.**

- Each curated presynaptic receptor gene has an activation node `RCPT_<gene>`: "the gene feeds it (member_of, +1) and
  so does its endogenous ligand outside the cell (activates, +1; the linearisation of occupancy x expression around
  baseline is the sum of the two)" (`mechanistic_pathway_learning/graph/neurotransmission_regulation.py`). So an
  amount input to a receptor already exists, as the gene, and the product is already taken as a sum.
- Compounds enter at `PROTEIN:<gene>`: 38 on `PROTEIN:DRD2`, 28 of them with sign -1
  (`docs/records/2026-11/tardive_dyskinesia_construct_2026-11-07.md`, v5 graph of 5 November, measured 7 November).
  Whether a compound's entry node and the receptor's activation node are one state in the propagation could not be
  checked here.
- No closed adaptation loop exists for any psychiatric receptor, and 94 of 116 GRK and arrestin edges into
  GPCR-family genes were signed as activating (`docs/records/2026-10/missing_physiology_review.md`, measured
  14 October 2026 on `graph_full_neuronal`, an earlier graph: history, not a statement about v5).

---

## 2. What is measured

Read 5 December 2026. Abstracts through the PubMed connector, each record's bibliographic fields confirmed against
its Europe PMC record; two full texts (Tadokoro et al. 2012; Vinkers and Olivier 2012). Every source is a journal
article; none is a preprint (section 11).
"Number" below means the density of binding sites (Bmax or a binding potential), which is what these methods see.
**Each row is one method in one preparation, and no two rows of different receptors share a method, so a comparison of
magnitudes across receptors is method-dependent in the sense of the uniform-method rule and is not read as
physiology.** Within a receptor, the rows that disagree are marked.

### 2.1 Dopamine D2

| finding | species, region | method | exposure | source |
| --- | --- | --- | --- | --- |
| "a 20 to 25% increase in striatal dopamine receptor binding" | rat, striatum | radioligand binding on membranes | chronic antipsychotic treatment | Burt, Creese and Snyder 1977 (held in `docs/references.bib`; quoted from the item 11 record, not re-read) |
| "20-40% increases in D2 receptor number and 100-160% increases in the proportion of D2 receptors in the high-affinity state" | rat | binding, during ongoing treatment | haloperidol, olanzapine | Samaha et al. 2007 (quoted from the item 11 record, not re-read) |
| Upregulation "maximal at 1-week withdrawal (35+/-5%) and still detectable at 2-week withdrawal (20+/-3%)" after continuous 80 per cent occupancy; "Continuously moderate (60% for 24 h/day) or transiently high (80% for a few hours/day) D(2)-receptor blockade did not produce any of these effects" | cat, striatum | [11C]raclopride PET with Scatchard analysis, before treatment and after withdrawal | haloperidol 4 weeks, bolus against constant infusion | Ginovart et al. 2009 |
| Binding potential up 34 per cent, 14 days after withdrawal; the largest rise (98 per cent) in a patient with "severe and persistent TD" | human, n = 9 | [11C]raclopride PET | long-term antipsychotic treatment | Silvestri et al. 2000 (quoted from the item 11 record, not re-read) |
| Bmax and KD "significantly increased only in patients in whom neuroleptic medication had been given within a three-month period before death"; KD normal "within 2 weeks" of withdrawal "and a slower reduction of Bmax values"; "no difference in 3H-spiperone binding between patients with and without movement disorders (tardive dyskinesia or extrapyramidal symptoms)" | human post mortem, putamen, 27 patients and 27 controls | [3H]spiperone Scatchard | clinical treatment | Kornhuber et al. 1989 |
| Bmax "averaged 153% and 126% higher" than vehicle and aripiprazole after 14 days; after 28 days haloperidol "averaged 240%" higher than vehicle; aripiprazole no different from vehicle; aripiprazole after haloperidol 49 per cent lower than haloperidol after haloperidol; Kd without pairwise difference; locomotor response to methamphetamine about 80 per cent higher after haloperidol | rat, rostral striatum, n = 5 and 4 a group | [3H]raclopride saturation binding on homogenate, seventh day after pump removal | minipump, haloperidol 0.75 mg/kg/d, aripiprazole 1.5 mg/kg/d | Tadokoro et al. 2012 (full text) |
| "Chronic treatment of rats with reserpine produced a 21% increase in the density of striatal D2 dopamine receptors of mature, but not senescent, rats"; repopulation after irreversible blockade "adequately described by a model assuming a constant rate of receptor production and a rate of degradation that was dependent on receptor concentration" | rat, striatum | [3H]spiperone after EEDQ | reserpine (transmitter depletion) | Norman, Battaglia and Creese 1987 |
| "a single dose of a neuroleptic can elicit dopaminergic supersensitivity in animals. On the other hand, the clinical syndrome of tardive dyskinesia takes many months of years to develop"; supersensitivity "persists for a period proportional to the lenght of the neuroleptic treatment" | review of animal work | behavioural and binding | | Muller and Seeman 1978 |

**Disagreement, recorded beside the rows.** Tadokoro et al. 2012 report a rise of 2.5-fold (14 days) and 3.4-fold
(28 days) where four other studies report 1.2- to 1.4-fold. The studies differ in ligand, preparation, dose, the day
of measurement and group size (5 and 4), so the difference is method-dependent and is not settled here. What that
study is used for below is its *ordering* (haloperidol above aripiprazole and vehicle; aripiprazole reversing the
rise), which does not depend on the size.

**What the D2 rows say.** (i) The direction is the homeostatic one from both sides: less signalling, by a blocker or
by depleting the transmitter, raises the number. No study of an agonist lowering D2 number was read. (ii) The size is
20 to 40 per cent in three species by two kinds of method, binding on membranes and PET. (iii) It needs occupancy that
is high and sustained: none at a continuous 60 per cent, none at a transient 80 per cent. The item 11 record has the
behavioural form of the same finding (Turrone et al. 2003, 2005). (iv) It forms within 2 to 4 weeks and decays over
weeks: from 35 to 20 per cent between the first and second week after stopping in the cat (two points, which if the
decay were exponential would be a half-life of about 9 days; this pass's arithmetic), and gone by 3 months in man.
(v) In one study a partial agonist given at the same receptor did not raise it; that study took occupancy from the dose
and did not measure it (3.3), so it shows an ordering and is not the evidence for what drives the rise. That
evidence is the reserpine row here and the denervation row of 2.6.

### 2.2 5-HT2A under antidepressants and other compounds

| finding | species, region | method | exposure | source |
| --- | --- | --- | --- | --- |
| "Long-term, but not short-term, antidepressant treatment decreases the numbers of both serotonin and beta-adrenergic receptors. The decrease ... is most marked for [3H]spiroperidol-labeled serotonin receptors and is characteristic for antidepressants of several classes" (no size in the abstract) | rat, frontal cortex | [3H]spiroperidol binding | antidepressants of several classes | Peroutka and Snyder 1980 |
| "Subjects aged 20 to 30 years had a 10% decrease in 5-HT(2A) binding potential after treatment, whereas subjects aged 30 to 40 had no change" | human, cortex, 19 patients | [18F]setoperone PET, each patient before and after | paroxetine 20 mg/d, 6 weeks | Meyer et al. 2001 |
| "a significant decrease in 5-HT2 receptor binding ... in frontal, temporal, parietal, and occipital cortical regions" (no size in the abstract) | human, cortex, 10 patients | [18F]setoperone PET, before and after | desipramine, 3 to 4 weeks | Yatham et al. 1999 |
| Decrease "evident within 3 days", "not demonstrable after the first LSD dose", "still present 48 hours, but not 96 hours, after the last administration"; 5-HT1A, 5-HT1B, beta, alpha and D2 binding unchanged | rat, cortex | radioligand binding | LSD 130 micrograms/kg daily, 5 days | Buckholtz et al. 1990 |
| "the paradoxical phenomenon of 5-HT(2A) receptor down-regulation by chronic treatment with antidepressants and antipsychotics"; "antagonist-induced internalization of 5-HT(2A) receptors and other G protein-coupled receptors" | review | | | Gray and Roth 2001 |
| "no consistent alteration in the cortical serotonin receptor densities throughout the 12 weeks of DMI administration" | rat, cortex | radioligand binding (the ligand is not named in the abstract) | desipramine 6 mg/kg/d, up to 12 weeks | Bergstrom and Kellar 1979 |
| After about 90 per cent irreversible loss, "a recovery of S2 serotonin receptors back to 74% of the original receptor population" at 7 days | rat, cortex | [3H]ketanserin after EEDQ | | Battaglia et al. 1986 |

**Disagreement, recorded beside the rows.** Bergstrom and Kellar 1979 found no consistent change in cortical serotonin
receptor density under desipramine where Peroutka and Snyder 1980 found a decrease under antidepressants of several
classes and Yatham et al. 1999 a decrease under desipramine in patients. The first abstract does not name its ligand;
if it labelled the 5-HT1 site, as tritiated serotonin does, the two rat studies measured different receptors. That is
a reading to check in the full text, which was not read.

**What the 5-HT2A rows say.** Agonist drive lowers the number, quickly (3 days under LSD) and reversibly (gone by
96 hours), and a reuptake inhibitor that raises serotonin does the same in young patients, by about 10 per cent.
**Antagonists lower it too.** So 5-HT2A number is not a decreasing function of the receptor's signalling, and a
homeostatic edge at `HTR2A` would give the wrong sign for every antagonist among the 16 admitted compounds (of
110) of `configs/centrally_acting_drugs.csv` that list it (the file's columns read here do not give the action, so
how many of the 16 are antagonists was not counted).

### 2.3 Beta-adrenoceptors

| finding | species, region | method | exposure | source |
| --- | --- | --- | --- | --- |
| "a 35 to 40% decrease in the density of beta adrenergic receptors"; isoproterenol-stimulated cAMP down 35 to 45 per cent, EC50 unchanged; "maximal decreases being observed within 5 to 7 days"; "Within 7 days after cessation ... returned to normal"; blocked by neonatal 6-hydroxydopamine; propranolol "led to increases in maximal ISO-stimulated cAMP accumulations and beta adrenergic receptor density" | rat, cerebral cortex | [125I]iodohydroxybenzylpindolol binding; cAMP in slices | desipramine 7 to 21 days; pargyline; iprindole; propranolol | Wolfe et al. 1978 |
| Cortical density decreased "After 1 week" and "throughout a 12-week administration period"; subcortical only "after 6 weeks"; hippocampus lowered, striatum not; alpha binding unchanged | rat | [3H]dihydroalprenolol binding | desipramine 6 mg/kg/d | Bergstrom and Kellar 1979 |
| "By day 5 of propranolol administration the density of beta-adrenergic receptors had increased 43 +/- 4%"; after abrupt withdrawal the compound left plasma "within 24 h" and density "did not return to pretreatment level for several days"; orthostatic rise in heart rate increased "during the first 48 h after propranolol withdrawal" | human, lymphocyte membranes | [125I]iodohydroxybenzylpindolol binding | propranolol 160 mg/d, 8 days | Aarons et al. 1980 |
| "a 50 to 56 per cent reduction in beta-receptor density, a 45 per cent reduction in maximal isoproterenol-mediated adenylate cyclase stimulation" | human, failing left ventricle, 11 against 6 | radioligand binding (the ligand is not named in the abstract) | heart failure, not a compound | Bristow et al. 1982 |

Banerjee et al. 1977 (*Nature* 268:455) and Glaubiger and Lefkowitz 1977 (*Biochem Biophys Res Commun* 78:720) are the
first reports of the two directions; PubMed holds no abstract for either, so nothing is quoted from them and they are
not proposed for the bibliography.

**What the beta rows say.** Both directions are measured, in brain and in human tissue: more transmitter lowers the
number, a blocker raises it. Number and maximal response fall together by the same share with the EC50 unchanged, so
here number does account for the loss of function. The time constant is days in both directions. And the fall under
desipramine is **presynaptically mediated**: the compound does not bind the receptor, and removing the noradrenergic
terminals removes the effect. The human study is also the cleanest picture of a withdrawal state: the compound gone
within a day, the receptors still raised for several, and a raised response in that window.

### 2.4 GABA_A under benzodiazepines

| finding | species, region | method | exposure | source |
| --- | --- | --- | --- | --- |
| Benzodiazepine-site binding decreased "primarily between days 4 and 7, with an approximately 50% decrement in each region by day 7"; "Apparent affinity in vivo at the receptor was unchanged in cortex"; tolerance on the rotarod over the same days; "Muscimol-stimulated chloride uptake into cortical synaptoneurosomes was decreased at day 7" | mouse; cortex, hypothalamus, hippocampus | specific uptake of [3H]Ro15-1788 in vivo; "Similar results were observed in membrane preparations" | lorazepam by osmotic pump, 1 to 10 mg/kg/d, 14 days | Miller et al. 1988 (I) |
| After stopping: binding "returned to control levels by day 2 ... but had increased above controls at day 4", and "returned to control levels by day 7"; open-field activity "increased at 4 days", control by day 7; chloride uptake "increased at day 4" | mouse, several regions | the same, and [3H]flunitrazepam on membranes | lorazepam 2 mg/kg/d for 7 days, then stopped | Miller et al. 1988 (II) |
| "decreased postsynaptic sensitivity to GABA", "seen when diazepam administration was three weeks or longer", reversed "rapidly" by the antagonist Ro15-1788; "a decrease in the ability of GABA to enhance benzodiazepine binding ... without significant changes in benzodiazepine binding site density or affinity" | rat; dorsal raphe (iontophoresis), cerebral cortex (binding) | iontophoresis of GABA onto single cells; radioligand binding | diazepam, 3 weeks or longer | Gallager et al. 1984 |
| "the majority of the studies essentially do not show any significant difference in subunit expression"; "a general central downregulation or even consistent region-specific changes in GABA A receptor expression after chronic benzodiazepine use are not supported by the literature"; of the 1984 study, "a 50% decrease in the GABA enhancement of benzodiazepine-binding" | review of animal and human work | | | Vinkers and Olivier 2012 (full text) |

**Disagreement, recorded beside the rows.** Miller et al. found the benzodiazepine site halved in the mouse within a
week of lorazepam; Gallager et al. found no change in its density in the rat after three weeks of diazepam, and the
2012 review, which had the later literature, concludes that a general fall in number is not supported. Species,
compound, route, duration and assay all differ, so the disagreement is method-dependent and is not settled here; the
review itself notes that results depend on whether the compound is given by daily injection or by minipump.

**What the GABA_A rows say.** (i) The function adapts in the homeostatic direction in both laboratories: less
response to GABA or to muscimol after weeks of a positive modulator. (ii) Whether the *number* changes is disputed,
and the adaptation the review holds best supported is uncoupling, "a decreased ability of benzodiazepines to enhance
GABA-induced IPSPs", which is a change of gain with no change of number and is reversed within minutes by an
antagonist. So for this receptor a node that stands for number alone would have nothing agreed to hold. (iii) After
stopping, binding and function do not relax back to control: they pass through it and are *above* control at day 4,
with raised activity on the same day. A state that relaxes at one rate toward a set point cannot pass through it, so
this needs a second slow state, or two processes of different speed. It is one laboratory's finding in one species.
(iv) The review separates the two things the lowered reading would join: "tolerance and withdrawal symptoms may
constitute separate entities" (zolpidem giving withdrawal with little tolerance).

### 2.5 Opioid receptors, transporters, nicotinic receptors, adenosine receptors

| finding | species, region | method | exposure | source |
| --- | --- | --- | --- | --- |
| "Total brain opioid receptors increased 1.9-fold by day 8 of naltrexone administration, after which no further increase was observed"; "a coordinated up-regulation of brain mu and delta receptors, but did not cause a significant change in the density or affinity of kappa or sigma receptors"; after stopping, "a return to nearly control levels ... in a period of 6 days"; morphine analgesia enhanced and falling "in parallel to opioid receptor density" | rat, whole brain | radioligand binding | naltrexone, chronic | Tempel, Gardner and Zukin 1985 |
| "a 41% [3H][D-Ala2-D-Leu5]enkephalin and 55% [3H] [D-Ala2-MePhe4-Gly(ol)5]enkephalin increase in radiolabeled opioid binding"; morphine's analgesic potency and lethality "increased 2.5 times"; "Treatment for 1 day did not produce any significant increases" | mouse, brain | radioligand binding | naltrexone pellet, 8 days | Yoburn et al. 1986 |
| "there are large gaps in understanding the molecular processes responsible for loss of MOR function after chronic exposure to opioids" | review | | agonists | Williams et al. 2013 |
| SERT density "decreased by 80-90% in SSRI-treated rats but not in those treated with phenelzine or DMI"; the test inhibitor "had no effect on the clearance of serotonin in SSRI-treated rats"; SERT mRNA "unaltered" | rat, hippocampus CA3 (binding), raphe (mRNA) | [3H]cyanoimipramine autoradiography; in vivo electrochemistry | minipump 21 days, paroxetine or sertraline | Benmansour et al. 1999 |
| "Bmax values were reduced by 70% and 60% in hippocampal and cortical membranes", Kd unchanged; "a 50% and 60% reduction of the in vitro 3H-5-HT uptake"; the prolongation of serotonin's effect "significantly greater" after 2 days of treatment than after 21 | rat, hippocampus, cortex, dorsal raphe | [3H]paroxetine binding on membranes, 48 hours after stopping; uptake in slices; unit recording | paroxetine 10 mg/kg/d, 21 days | Pineyro et al. 1994 |
| Norepinephrine-transporter binding and uptake "decreased in hippocampus and cortex after treatment with desipramine"; none with paroxetine; its mRNA "unchanged" | rat | [3H]nisoxetine binding; uptake | minipump 3 to 6 weeks | Benmansour et al. 2004 (the laboratory of the 1999 study) |
| "increased (-)-[3H]nicotine binding" in five of six regions; "an increase in the density of the receptors rather than a change in their affinity" (no size in the abstract) | human post mortem | [3H]nicotine binding on membranes | smoking | Benwell, Balfour and Anderson 1988 |
| Binding "significantly higher (250-300%)" in prefrontal and temporal cortex; "300 to 400% of control" by autoradiography; hippocampus 160 to 290 per cent of control | human post mortem, smokers against matched non-smokers | [3H]epibatidine and [3H]cytisine, homogenate and autoradiography | smoking | Perry et al. 1999 |
| "a significant increase in levels of A1-adenosine, nicotinic and muscarinic receptors, serotonergic receptors, GABAA receptors and L-type calcium channels" (no sizes in the abstract); a weaker antagonist "caused only an increase in levels of A1-adenosine receptors" | mouse, cerebral cortex | radioligand binding | caffeine and other xanthines by mouth | Shi and Daly 1999 |
| "an increase in the number of binding sites for [3H]-CHA ... without any change in receptor affinity" (no size), with tolerance of reticular neurons and of locomotion | rat, mesencephalic reticular formation | [3H]cyclohexyladenosine binding; unit recording | caffeine 5 to 10 mg/kg/d, 2 weeks | Chou et al. 1985 |
| A1 receptors "all ... shifted to the high affinity state" (33 per cent of them in controls); "a 35% enhancement" of A1-mediated inhibition of adenylate cyclase; beta-receptors 233 to 190 fmol/mg protein | rat, cerebral cortex | agonist binding with guanine nucleotide; cyclase; [125I]iodocyanopindolol | caffeine 0.1 per cent in water, 28 days | Green and Stiles 1986 |
| Complete tolerance, yet "no differences ... in number and affinity of adenosine binding sites or in receptor-mediated increases (A2 adenosine receptor) and decreases (A1 adenosine receptor) in cAMP accumulation"; "up-regulation of adenosine receptors is not the mechanism of tolerance" | rat, cerebral cortex | radioligand binding; cAMP | caffeine 60 to 75 mg/kg/d | Holtzman, Mante and Minneman 1991 |

**Disagreements, recorded beside the rows.** (a) *Opioid size*: 1.9-fold in the rat against 1.4- to 1.55-fold in the
mouse at the same day; species, ligand and dose differ (method-dependent). (b) *Adenosine*: Chou et al. and Shi and
Daly found the A1 number raised, Green and Stiles a shift of affinity state with a larger response, and Holtzman et
al. neither a change of number nor of response in the same region at a higher dose. Not settled here. (c) *SERT
size*: 80 to 90 per cent by autoradiography in CA3 against 60 to 70 per cent on membranes; two laboratories, two
ligands, the same direction.

**What these rows say.**

- *Opioid.* An antagonist raises mu and delta number within about 8 days, the response to an agonist rises with it
  and both return in about 6 days: the homeostatic sign, in two laboratories and two species. **The kappa receptor
  did not change under the same treatment**, so a measurement on one member of a receptor family does not carry to
  its neighbours. For *agonists*, which is what the admitted opioid compounds are, the review read does not put loss
  of function down to number.
- *Transporters.* The serotonin transporter is lost under its own inhibitors, by 60 to 90 per cent, with its
  transcript unchanged, and the norepinephrine transporter under its own inhibitor likewise. The loss followed the
  transporter's own inhibitor and not antidepressant treatment in general. **Whether it follows the inhibitor on the
  transporter or the raised transmitter is not separated by what was read**: phenelzine, which did not lower the
  transporter, would separate them only if it raised extracellular serotonin as much, and that was not read. Either
  way this is not a homeostatic response to less transport, which would be more transporters. Its consequence for
  the lowered reading is the opposite of a rebound: after stopping, transport is still reduced.
- *Nicotinic.* The agonist's users have 1.6 to 4 times the binding, in two laboratories, in man. The abstracts name
  the ligands and not the subunits, so tying this to `CHRNA4` and `CHRNB2` is a curation step not done here. The sign
  is the non-homeostatic one for an agonist. (That nicotine desensitises the receptor, which would make this a
  homeostatic response to less signalling, is a common account; no source for it was read in this pass, so it is
  not asserted.)
- *Adenosine.* Disputed in number. One study shows adaptation spreading well beyond the receptor the compound
  blocks, and another a fall in beta-receptors under caffeine, which is adaptation at a receptor the compound
  reaches only through the network.

### 2.6 How fast: turnover in physical units

The item 11 record asks that each slow marking rest on sources. The repopulation of a receptor after irreversible
inactivation gives its turnover directly: production at a rate r, loss at a rate constant k times the amount, so a
change in either moves the amount to its new level with time constant 1/k.

| receptor | value | species, region | method | source |
| --- | --- | --- | --- | --- |
| D2 | "the receptor degradation rate constant in the denervated striatum (0.0054/h) was equal to that in the intact striatum (0.0052/h)"; reappearance 2.8 fmol/mg protein/h intact, 3.8 denervated; recovery "approximately 9% of control binding per day" | rat, striatum | [3H]spiroperidol after EEDQ | Neve, Loeschen and Marshall 1985 |
| D2 | vehicle "k = 0.0049.h-1; r = 1.10 pmol.h-1/g protein", half-time of recovery 141.4 h; after 21 days of (-)-stepholidine, density up 43.7 per cent with k = 0.0082 and r = 2.65, half-time 84.5 h | rat, striatum | radioligand binding after EEDQ | Zou, Cai and Jin 1996 |
| D2 | the model form: "a constant rate of receptor production and a rate of degradation that was dependent on receptor concentration"; reserpine: density up 21 per cent "accompanied by an increase in the initial recovery rate" | rat, striatum | [3H]spiperone after EEDQ | Norman, Battaglia and Creese 1987; Leff, Gariano and Creese 1984 ("chronic reserpine treatment, which produces dopamine receptor up regulation, also produces accelerated receptor recovery") |
| D1 | half-life 53 h (controls) | rat, neostriatum | [3H]SCH23390 after EEDQ | Dewar, Paquet and Reader 1997 |
| D1 | k 0.0048 /h, half-time 144.4 h | rat, striatum | binding after EEDQ | Zou, Cai and Jin 1996 |
| D1 | k "from 0.0163 to 0.0315 h-1"; "a considerably faster turnover than the D2 receptor" | rat, four forebrain regions | [3H]SCH23390 autoradiography after EEDQ | Fuxe et al. 1987 |
| 5-HT1A, 5-HT1B | "half-lives of receptor recovery (124.1 versus 212.5 hr)", k = 0.0056 and 0.0033 /h | rat, cortex | binding after EEDQ | Pinto and Battaglia 1994 |
| 5-HT2A | production and loss "markedly greater than the respective values for the 5-HT1 subtypes"; back to 74 per cent of the original population at 7 days after about 90 per cent loss | rat, cortex | [3H]ketanserin after EEDQ | Pinto and Battaglia 1994; Battaglia et al. 1986 (one laboratory) |

**The D2 half-life.** Two laboratories, the same kind of experiment: k of 0.0052 and 0.0049 per hour, a half-life of
133 to 141 hours (**5.6 to 5.9 days**) and a time constant 1/k of 8.0 to 8.5 days (this pass's arithmetic from the
first; the second states its half-time). Norman et al. 1987 and Leff et al. 1984 hold their own numbers in full texts
this pass could not read (section 11, refusals); they give the model form and the direction and are not the source
of the value. The cat PET decay after withdrawal, from 35 to 20 per cent in a week, is a half-life of 8.7 days if
exponential: the same order, by another method in another species (method-dependent).

**Disagreement, recorded beside the rows.** The three D1 values span a half-life of 22 to 144 hours; homogenate
against autoradiography and the ligand differ. D1 is not an entry receptor of the cases this record turns on and the
spread is not settled here.

**What the turnover rows say.** (i) Receptor amount is a quantity with a production and a loss, and **where the
route of a change was measured, the rise came through production**: denervation raised D2 reappearance by a third
with the loss constant unchanged (a steady state r/k of 704 against 538 fmol/mg, a rise of 31 per cent by this
pass's arithmetic); stepholidine raised production 2.4-fold against a 1.7-fold faster loss (a ratio of 1.44, the
measured 43.7 per cent). So an amount node with an input on its production is the measured form, not a device.
(ii) The time constants are **days**: about 8 for D2, 7 and 13 for 5-HT1A and 5-HT1B, less for 5-HT2A. That agrees
with the adaptation rows above: beta-receptors within 5 to 7 days, opioid by day 8, the benzodiazepine site by day
7, 5-HT2A within 3. With a time constant of 8 days a step is 83 per cent complete at 2 weeks and more than 99 per
cent at 6. (iii) So the slow marking of the item 11 record has a measured basis: these states are four or more
orders of magnitude slower than synaptic transmission and one or two slower than most compounds leave the body. Where
a compound leaves no faster than the receptor relaxes (a depot formulation, a half-life of days), the two are not
separated and the lowered plateau is never visited.

### 2.7 Number times occupancy: the arithmetic the designs turn on

This pass's own arithmetic on the numbers above
(`receptor_plasticity_design_2026-12-05_product_and_gate_arithmetic.py`, output beside it; it reads no graph).
Read a receptor's signalling, relative to rest, as amount times unblocked share. Then for a blockade b and a rise in
amount a, the deviation from rest is (1 + a)(1 - b) - 1 = a - b - ab.

| blockade b | rise a | product | sum (a - b) | share of the blockade the rise restores, product |
| --- | --- | --- | --- | --- |
| 0.60 | 0.35 | -0.46 | -0.25 | 23 per cent |
| 0.80 | 0.20 | -0.76 | -0.60 | 5 per cent |
| 0.80 | 0.35 | -0.73 | -0.45 | 9 per cent |
| 0.80 | 0.40 | -0.72 | -0.40 | 10 per cent |
| 0.95 | 0.35 | -0.93 | -0.60 | 2 per cent |
| 1.00 | 0.35 | -1.00 | -0.65 | none |

- **During exposure, more receptors rescue little.** At the occupancy where the rise is measured (80 per cent, in
  the cat) the 35 per cent rise restores 0.07 of the 0.80 lost. The sum credits it with 0.35, five times as much,
  and at full blockade leaves a receptor with no free site signalling at a third of rest.
- **After exposure, the whole rise shows.** At b = 0 product and sum agree: +0.35. The two forms differ only by the
  cross term ab, which is largest exactly where the antipsychotic rows sit.
- **Signalling is above rest only below a blockade of a/(1 + a)**: 17, 26 and 29 per cent for rises of 20, 35 and 40
  per cent. So with number alone a dose *reduction* that leaves occupancy at, say, 60 per cent does not put D2
  signalling above rest (-0.46); only something close to a full withdrawal does. The sum would put the crossing at
  b = a and so overstates how early it comes.
- **A single gain does not fit the two occupancies measured.** If the amount followed the signalling as a power law
  through the 80 per cent point, the same law predicts a rise of 19 per cent at 60 per cent occupancy, where the cat
  study found none. With two points the form is a threshold somewhere between 60 and 80 per cent and nothing finer.
- The coordinate matters for these sizes. The item 11 record made the same comparison in logarithms (a rise of 20 to
  40 per cent restores 9 to 28 per cent of a 70 to 88 per cent blockade); in fractions the same rows give 4 to 17 per
  cent. Both say number alone is a small share. Section 10 takes up which coordinate the registered state is in.

---

## 3. The three designs of item 12

Item 12 names three designs "that keep the propagation linear in the field". Each is given here with what it needs,
its parameters, and how it serves the three plateau families of the item 11 record: *acute* (slow states held at
rest), *adapted* (the registered readout) and *lowered* (slow states held at their adapted values while the exposure
is stepped back down). Notation as in 2.7: at a receptor node, x is the deviation from rest that its other inputs
(transmitter, compound) give, a is the rise in amount, and b a blockade.

### 3.1 Design 1: a slow per-node gain, read in a second, adapted pass

**What it is.** The device row 9.81's review names for a product of two states: "a two-pass gate (the gate read
from a settled first pass and held fixed in a second, each pass a contraction)". A first solve is run with every
gain at 1. Each adapting receptor's settled state is read, a gain g = f(state) is formed, held, and a second solve
is run with the receptor's rows multiplied by g.

**What it needs.**
- A list of adapting receptors and, for each, the function f: at least a sign and one size.
- A statement of *which* rows the gain multiplies and how. This is not a detail. Item 12 describes the adaptation
  as "a change of gain, as the shunt of item 10 is, rather than of value", and a gain on the rows into a node of a
  deviation field multiplies the deviation: (1 + a) x. That is **not** what more receptors do. More receptors
  multiply the signalling, 1 + x, so the deviation is (1 + a)(1 + x) - 1 = x + a + a x. The row gain is missing the
  term a, the resting tone carried by the added receptors, and that term is the whole of the withdrawal state: at
  x = 0 the row gain gives 0 where the product gives +0.35. It is also wrong during exposure, in the wrong
  direction: at a blockade of 0.8 it gives -1.08, a *deeper* deficit than the acute one and below the floor, where
  the product gives -0.73 (the arithmetic script's part 9). So design 1 taken literally, as a gain on a deviation,
  fits neither the adapted nor the lowered family. It has to be a gain on the node's *level*, which in deviation
  terms is a row gain **and** an added input a at the node.
- The occupancy-driven version item 12 words ("driven by integrated occupancy") needs each compound's occupancy at
  each receptor, which is not built (row 9.81, the review's point (vi): "no model path computes an occupancy"). The
  activity-driven version needs only the first pass.

**Parameters.** One function per adapting receptor, or one shared. With the power-law form of 2.7 that is one
exponent. Because the gain is read from the *acute* state, the exponent that reproduces a measured rise is the one
the experiments report directly, the rise against the acute blockade (0.19 for D2 from the cat study, with 0.11 to
0.21 from rises of 20 to 40 per cent); read instead as the exponent of a self-consistent loop (0.23), the same two
passes overshoot, giving an amount of 1.45 against the measured 1.35 (the script's parts 3 and 4).

**Fit to the families.**
- *Acute*: the first pass. It is computed anyway, so the acute family costs nothing extra.
- *Adapted*: the second pass. One further linear solve.
- *Lowered*: the gains held, the exposure stepped down; one further linear solve a level. With the gain on the level
  it gives +a at zero exposure. With the gain on the deviation it gives nothing.

**What it does not give.** The gain is not a node. It has no state the head or a module can read, no profile under
9.158, and nothing a gene perturbation of the receptor can act on. And a pass-two change at one receptor does not
feed the gain of another: an adaptation that follows from another adaptation (the fall in beta-receptors under
caffeine, 2.5) needs a third pass.

### 3.2 Design 2: a receptor-amount node with an adaptive edge

**What it is.** A node for the receptor's amount, an edge from the receptor's activity into it (sign -1 where the
adaptation is homeostatic) marked slow, and the amount feeding the receptor (+1). The second edge already exists in
form: the gene "feeds it (member_of, +1)" at each `RCPT_<gene>` node (section 1). In a linear field this is the
two-edge loop of the item 11 record's section 4.2, with loop gain kappa: acute x, adapted x / (1 + kappa), lowered
-kappa x / (1 + kappa) at zero exposure.

**What it needs.**
- The amount nodes and the adaptive edges, curated, each with a sign and two sources (the manual curation rule).
  Whether the gene node can serve as the amount node, or a separate node is needed so that a gene perturbation
  (a change in production) and the adapted amount stay distinct, is a question for the graph (section 8).
- The slow marking of the item 11 record on each adaptive edge. Section 2.6 gives it a measured basis: time
  constants of about 8 days for D2 and 7 to 13 for two 5-HT1 subtypes, against synaptic transmission.

**Parameters.** One gain an adaptive edge, or one for the relation.

**Fit to the families.** All three, by clamping: the edge held at rest, free, and the amount held at its adapted
value. No pass beyond the item 11 record's own.

**Where it matches what is measured.** The amount is a quantity with a production and a loss, and where the route
of a change was measured the change came through production (Neve et al. 1985; Zou et al. 1996; 2.6). An edge into
an amount node is that, read at steady state. The edge is driven by the propagated state at the receptor, so it
works for a receptor the compound reaches only through the network (desipramine and the beta-adrenoceptor, 2.3),
for depletion and denervation (reserpine and D2, 2.1), and for a gene perturbation. And the node has a state: a
module can hold it and a perturbation of the receptor's gene acts on it.

**Where it does not.**
- *It is the sum.* The amount enters the receptor by an added edge, so the adapted deviation is x + a. Under the
  fractional reading that credits the rise with five times what it restores at a blockade of 0.8, leaves a receptor
  with no free site signalling at -0.65, and for an agonist with a lowered amount can pass below the floor (2.7 and
  section 4).
- *One linear gain has no threshold.* The cat study found no rise at a continuous 60 per cent and 35 per cent at 80
  (2.1); a linear edge gives three quarters of the 80 per cent rise at 60.
- *The edge's sign cannot express a change that follows the size of a deviation and not its direction.* 5-HT2A
  number falls under agonists and antagonists alike (2.2). No signed edge from the receptor's activity does that.
- *In the adapted family the amount is proportional to its receptor's state for every compound*, so it tells the
  head nothing the receptor did not. What is new is in the other two families.

### 3.3 Design 3: an adaptation term at entry

**What it is.** A per-perturbation scaling of the seed: a compound that enters at a receptor with input u is given
the adapted input, (1 + a(u))(1 + u) - 1, in an adapted reading, and +a(u) in a lowered one.

**What it needs.** A function a(u) per entry receptor. To mean anything it needs u to be an occupancy (37h and 37k,
not built). No new node, no edge, no second solve: the adapted and lowered inputs are computed before propagation.

**Parameters.** One function per entry receptor, or one shared.

**Fit to the families.** It can produce an input for each of the three. But on a linear field a rescaled seed
rescales everything downstream of it alike, so for a compound with one target the acute and adapted fields differ by
a factor and predict the same symptoms in the same order; it changes only the balance between the targets of a
compound with several. The lowered input is the one place it gives something new, a seed of opposite sign at the
receptor the compound blocked.

**Why it cannot be the general form.** What drives the change is the receptor's signalling and not the compound
sitting on it, and the clean evidence is the cases where no compound sits on it:
- desipramine lowers cortical beta-adrenoceptors, which it does not bind, and not after the noradrenergic terminals
  are removed (Wolfe et al. 1978);
- depleting dopamine with reserpine raises D2 number (Norman et al. 1987; Leff et al. 1984), and denervation raises
  D2 production (Neve et al. 1985);
- chronic caffeine was followed by fewer beta-receptors in one study (Green and Stiles 1986; that caffeine does
  not itself bind them was not read here, so this is the weakest of the three).

The first two have no entry at the adapting receptor, so an entry term adapts nothing in them; nor in a gene
perturbation, which has no seed at a receptor it reaches by propagation. An entry term also leaves the receptor's
response to every *other* input unchanged, which is what item 12 says the adapted amount changes ("what every later
input to that receptor does").

*A correction to the first pass's wording, which the section 0 of this record carried until it was revised.*
Tadokoro et al. 2012 was read there as showing that aripiprazole "occupied D2 receptors and raised their number not
at all". The full text does not measure occupancy; it takes it from the dose, and says "it is still controversial
whether ARI is a D2 receptor partial agonist". The study shows an ordering (haloperidol raised number,
aripiprazole did not) that fits a signalling drive, and is not the evidence for it.

**Where it is the right form.** The three non-homeostatic cases of section 2 are the ones an activity-driven edge
cannot hold, and in two of them the sources read tie the change to the ligand on the protein: "antagonist-induced
internalization of 5-HT(2A) receptors" (Gray and Roth 2001, a review), and the loss of each transporter under its
own inhibitor and not under the other's (Benmansour et al. 1999, 2004; Pineyro et al. 1994), though 2.5 notes the
inhibitor and the raised transmitter are not separated there. So design 3 is not empty: it is the candidate form
for a change driven by binding, receptor by receptor, each its own decision. It is not proposed for D2 or the
beta-adrenoceptor.

### 3.4 The three side by side

| | design 1: second-pass gain | design 2: amount node, adaptive edge | design 3: term at entry |
| --- | --- | --- | --- |
| driven by | the receptor's settled state (or occupancy, not built) | the receptor's propagated state | the compound's own input |
| reaches a receptor the compound does not bind | yes | yes | no |
| gene perturbations | yes, by the first pass | yes | no |
| amount times signalling | the product, if the gain is on the level; wrong in both families if on the deviation | the sum | the product, at the seed only |
| a threshold in the drive | any function of the first pass | not with one linear gain | any function of the seed |
| a state a module or the head can read | none | the amount node | none |
| changes the response to other inputs | yes | no (added, not multiplied) | no |
| acute family | the first pass, free | edge held at rest | the seed as it is |
| adapted family | second pass | the registered solve | rescaled seed: one target, the same field scaled |
| lowered family | gains held; +a at zero only if on the level | amount held; +a at zero | a seed of +a |
| new parameters | a function a receptor | a gain an edge | a function a receptor |
| extra solves | one a family | none beyond the families | none |
| a non-homeostatic sign | any function, but not one tied to binding | a positive edge (a positive loop); not an even response | the natural form where binding drives it |

No one of the three fits what is measured. Design 2 has the right object (an amount with a production, driven by
signalling) and the wrong arithmetic; design 1 has the right arithmetic and no object; design 3 has neither for the
homeostatic receptors and is the natural form for the binding-driven ones. Section 9 recommends the combination and
says what it rests on.

---

## 4. Product against sum

Section 2.7 has the table. This section says what follows for the design, and where the answer depends on a
reading that is the owner's to settle.

**4.1 The two forms differ by one term, and the term is the design question.** With the amount at 1 + a and the
receptor's other inputs at x, the product is x + a + a x and the sum is x + a. The graph takes the sum today, and
says so: "the linearisation of occupancy x expression around baseline is the sum of the two"
(`neurotransmission_regulation.py`). A linearisation around baseline is good near baseline. The cases this item
exists for are not near it: an antipsychotic at 60 to 80 per cent occupancy has x between -0.6 and -0.8, and there
the cross term a x is 60 to 80 per cent of a, with the opposite sign.

**4.2 What the sum gets wrong, in the fractional reading.**

| quantity | product | sum | consequence of using the sum |
| --- | --- | --- | --- |
| signalling under 80 per cent blockade with a rise of 35 per cent | -0.73 | -0.45 | tolerance during exposure overstated five times |
| the same at full blockade | -1.00 | -0.65 | a receptor with no free site signals at a third of rest |
| the blockade below which signalling is above rest | 26 per cent | 35 per cent | a dose reduction reads as a rebound too early |
| an agonist deficit of 0.8 with the amount down 0.4 | -0.88 | -1.20 | below the floor of 37f (2), which would clip it and hide the error |
| zero exposure, amount still raised | +0.35 | +0.35 | none: the forms agree |

So the sum is exact for the fully withdrawn state and wrong, always toward too much adaptation, wherever the
compound is still present. For the *lowered* family that matters at every level but the last: stepping the exposure
down through the item 40 levels, the sum crosses rest at b = a and the product at b = a / (1 + a).

**4.3 What the product needs.** The term a x: the amount's rise times the receptor's other inputs. That is a gain
on the rows into the receptor node, set by the amount. Held fixed within a solve, it leaves the solve linear in the
field, which is the condition item 12 set. So the product is the sum the graph already has (the amount's added
edge) plus design 1's gate on the receptor's other rows, with the factor read from the amount node. Neither alone is
the product (the script's part 9): the added edge alone is the sum, and the row gain alone is zero at rest and
deepens a blockade.

**4.4 The coordinate decides whether any of this is needed, and the two records differ on it.** The item 11 record
works in logarithms, where amount times occupancy *is* amount plus occupancy, exactly, and the two-edge loop needs
no gate ("the moderator model sits on the signed graph exactly, as one slow node and two edges"). This record works
in fractions of rest, where it is not. Both are right about their own coordinate. Which one the registered state is
in is settled, as far as the registered text goes, by amendment item 37f (2): "a floor at -1 for every node,
activity not being able to fall below zero". A logarithmic deviation has no floor at -1: a quantity at 10 per cent
of rest is at -2.3 and one at zero is at minus infinity. A fractional one has exactly that floor. Row 9.81's review
says the same from the other side: "Under the fractional reading a floor at -1 needs no base state". So under 37f
the state is a fraction, the product is not a sum, and the gate is needed. On the linear encoder as built, which
has no floor, either reading can be held, and the two differ little for small deviations: at x = -0.1 the cross
term is a tenth of a. **This record does not rule which reading holds; it points out that 37f's floor and the item
11 record's exactness cannot both be used at one node.** Section 10 lists it.

**4.5 With the affinity state counted as well as the number.** The item 11 record asked that this pass source the
adaptation as a whole. One laboratory reports, during ongoing treatment in the rat, "20-40% increases in D2
receptor number and 100-160% increases in the proportion of D2 receptors in the high-affinity state" (Samaha et
al. 2007, quoted from the item 11 record, not re-read). If the functional amount is number times the high-affinity
share, it rises 2.4- to 3.6-fold (this pass's arithmetic, the script's part 7). Under the product that puts
signalling at 80 per cent blockade at -0.52 to -0.27, still below rest, and above rest below a blockade of 58 to 73
per cent. Two things follow, both conditional on one laboratory's sizes. First, the conclusion that the adaptation
does not cancel a high blockade survives the larger number; it is the item 11 record's limit ("cannot overshoot
while the exposure is held") by different arithmetic. Second, the crossing moves from "nearly full withdrawal" to
"a reduction to about 60 per cent", which is where the clinical statement the item 11 record quotes, a worsening
"immediately following dose reduction", would begin to be expressed. So whether a *reduction*, and not only a
*stop*, flips the sign at D2 depends on the coupling change and not on the number, and the coupling change has one
source.

---

## 5. Which nodes have any measurement, and what the rest take

Item 12's known limit: "Receptor number is not observed for most nodes, so a design that needs it per node needs a
prior or a default, and the pass should say which nodes have any measurement at all."

### 5.1 Two kinds of measurement, kept apart

- **A resting density.** Hansen et al. 2022 collate PET data "from more than 1,200 healthy individuals" into an
  atlas of "19 receptors and transporters across nine different neurotransmitter systems", replicated "in an
  independently collected autoradiography dataset" (abstract; the 19 are not named there and the full text was not
  read, so they are not listed here). That is a baseline, by region. **The design does not need it.** In a
  deviation field the amount node is a deviation from its own rest, and a rise of 35 per cent is the same number
  whatever the resting density. A baseline would matter only for comparing amounts between receptors, which the
  uniform-method rule would mark method-dependent anyway (a different tracer for each).
- **A change under sustained exposure.** This is what an adaptive edge needs: a direction, tied to a drive, from
  two independent sources. Section 2 is this pass's reading of it.

### 5.2 The table

"Admitted compounds" counts the rows of `configs/centrally_acting_drugs.csv` with verdict `admitted` (110) whose
mechanism targets include the gene; it is a stand-in for the entry table of the built graph, which was not on this
container, and is not a count on any graph. The file lists 159 distinct mechanism targets. **This pass searched the
receptors item 12 names and a few it met on the way, so a row marked "not searched" is exactly that and is not a
finding that no measurement exists.**

| target (admitted compounds) | change under sustained exposure | sources | drive separated from binding? | standing for an edge |
| --- | --- | --- | --- | --- |
| DRD2 (19) | rises 20 to 40 per cent under blockade and under depletion; turnover measured | seven for the direction (2.1), in three species; two laboratories for turnover | yes (reserpine, denervation) | **sign and size sourced; homeostatic** |
| ADRB1, ADRB2 (4, 3) | falls 35 to 40 per cent under raised transmitter, rises 43 per cent under a blocker | Wolfe 1978, Bergstrom and Kellar 1979, Aarons 1980, Bristow 1982 | yes (desipramine does not bind it; lesion removes the effect) | **sign sourced; homeostatic**; the abstracts read do not separate the two subtypes; size against drive not measured |
| OPRM1 (8), OPRD1 | rise 1.4- to 1.9-fold under an antagonist | Tempel 1985, Yoburn 1986 | no | sign sourced for blockade only; for agonists, which the admitted compounds are, the review read does not put the loss of function down to number |
| OPRK1 | no change under the same antagonist | Tempel 1985 (one source) | | a measured null, one source |
| HTR2A (16) | falls under agonists, under raised serotonin, **and** under antagonists | Peroutka and Snyder 1980, Meyer 2001, Yatham 1999, Buckholtz 1990, Gray and Roth 2001; one disagreeing abstract | no | **no signed edge from activity fits**; binding-driven candidate (3.3) |
| GABA_A subunits (8 to 10 each) | function falls under a positive modulator; number disputed | Miller 1988 against Gallager 1984 and Vinkers and Olivier 2012 | no | number not agreed; what is agreed is a change of coupling |
| SLC6A4 (4) | lost by 60 to 90 per cent under its own inhibitors | Benmansour 1999, Pineyro 1994 | no (2.5) | sign sourced; **not homeostatic** |
| SLC6A2 (4) | lost under its own inhibitor | Benmansour 2004 (one laboratory) | no | one source |
| CHRNA4, CHRNB2 (1) | binding 1.6 to 4 times higher in smokers | Benwell 1988, Perry 1999 | no | direction sourced in man; the tie to these two subunits is not made in the abstracts; **not homeostatic for an agonist** |
| ADORA1, ADORA2A (2) | disputed: raised, shifted in affinity state, or unchanged | Chou 1985, Shi and Daly 1999, Green and Stiles 1986, Holtzman 1991 | no | not agreed |
| ADRA2A to C (3) | one usable primary source a direction | Cerrito and Preziosi 1985; Hamilton 1990 (review status not determined, not cited alone) | no | below the two-source rule |
| HTR1A (4), HTR1B | turnover measured; unchanged under five days of LSD | Pinto and Battaglia 1994; Buckholtz 1990 | | no adaptation measured; the null is one source |
| DRD1 | turnover measured, three values that disagree | Dewar 1997, Zou 1996, Fuxe 1987 | | no adaptation read |
| HTR2C (10), L-type calcium channels (10), DRD3 (9), DRD4 (9), sodium channels (6), HRH1 (4), NMDA subunits (2 to 3), every other target | | | | **not searched** |

One caution on the DRD2 row: the ligands of the binding studies (spiperone, spiroperidol, raclopride) are what the
sources call D2 ligands; whether they separate D2 from D3 and D4 was not read here, so the row does not say that
D3 and D4 do not change.

**Count.** Of the 159 targets, two have a sourced, homeostatic sign with the drive separated from binding (DRD2;
the beta-adrenoceptors, subtypes not separated). One more has a sourced homeostatic sign for blockade only (mu and
delta opioid). Three have a sourced direction that is not homeostatic (HTR2A, SLC6A4, the nicotinic site). Two are
disputed (GABA_A number, adenosine A1). **A size measured against the size of its drive exists for one, D2, in one
study** (the cat PET study, at two occupancies).

### 5.3 The default for a node with no measurement

Three defaults are possible.

- **(a) No adaptive edge: the amount stays at rest.** What the model does today for every node.
- **(b) A homeostatic default: every receptor node adapts against its own signalling, with a shared size.**
- **(c) A learned default per relation or receptor class, sign free.**

**Recommended: (a), with the unmeasured targets listed as unmeasured and not as non-adapting.** The justification,
as the modelling rule asks, and it is not a numerical one:

1. *The rule asks for the version closest to physiology, and for an unmeasured receptor the physiology is not
   known.* The default that looks most physiological, (b), asserts a direction. Of the eight receptor classes this
   pass read with a sourced or disputed direction, three move the non-homeostatic way, two are disputed and one
   member of an adapting family did not move at all (kappa beside mu and delta). So on what was read, a homeostatic
   default would put a wrong-signed or unsupported edge on a large share of the receptors it was applied to. A
   wrong-signed adaptive edge is a physiological error with consequences: in the lowered reading it predicts a
   rebound of the opposite direction. That sample is the receptors people chose to study and argue about, not a
   random one, so the share is not an estimate; it is enough to show the direction cannot be assumed.
2. *An absent edge errs in a known direction.* It under-states adaptation. That is the limitation amendment item
   40 (3) already registers: "Chronic adaptation (receptor up- or down-regulation over weeks) is represented only
   where the graph holds its edges." (b) would replace a registered, one-sided limitation with an unregistered
   error of unknown sign.
3. *The manual curation rule applies to an adaptive edge as to any curated edge*: two independent sources a row.
   A default edge is a curated edge with no source.
4. *37g gives the same answer for (c)*: "a param with no bound should stay fixed only because there's no data
   on its bounds and leaving it unbounded leaves the amount of error it absorbs unbounded". A learned adaptation
   size for an unmeasured receptor has no bound from evidence, and with the sign free it could absorb any
   difference between the acute and lowered families.

What (a) costs, to be recorded with the decision if it is taken: receptors that do adapt are read as if they did
not, so their acute, adapted and lowered readings coincide; a compound acting at an unmeasured receptor gets no
withdrawal reading; and the list of measured receptors reflects where the literature looked, which is at the
targets of older medications.

**The prior for a node with a sign and no size.** The beta-adrenoceptor edge has a sourced sign, and sizes (35 to
40 per cent down, 43 per cent up), but the size of the drive behind those sizes was not read, so its exponent has
no bound of its own. Two options, for the owner: the exponent shared with D2's and clamped to D2's bounds (0.11 to
0.21, soft because the study is in an animal, by 37g's rule), stated as a prior borrowed from the one receptor
where the rise was measured against the blockade; or the edge held back until its own drive is sourced
(propranolol's occupancy at the dose of Aarons et al. 1980 would give it). The first is recommended, because the
borrowed quantity is a dimensionless exponent and not a magnitude compared between two receptors, and because the
edge's sign, which is what the lowered reading turns on, is sourced. It is an extrapolation and is to be marked as
one on the row.

---

## 6. Whether an adapted pass can predict withdrawal-emergent effects on the labels the project holds

Item 12: "Whether an adapted pass can predict withdrawal-emergent effects (a supersensitive receptor after the
drug is stopped), which would give the design a test on labels the project already holds."

### 6.1 The state is measured, directly, for four receptor classes

These are the measurements a lowered reading would have to reproduce, and none needs a symptom label.

| receptor | after stopping | source |
| --- | --- | --- |
| beta-adrenoceptor, human lymphocytes | the compound left plasma "within 24 h"; density "did not return to pretreatment level for several days"; the orthostatic rise in heart rate was increased "during the first 48 h" | Aarons et al. 1980 |
| mu and delta opioid, rat and mouse | density back "to nearly control levels ... in a period of 6 days"; the response to morphine enhanced and falling "in parallel to opioid receptor density"; potency "increased 2.5 times" | Tempel et al. 1985; Yoburn et al. 1986 |
| D2, cat and man | up 35 per cent at one week and 20 per cent at two weeks after stopping; binding potential up 34 per cent at 14 days | Ginovart et al. 2009; Silvestri et al. 2000 (from the item 11 record) |
| benzodiazepine site, mouse | at control by day 2, *above* control at day 4 with raised activity, at control by day 7 | Miller et al. 1988 (II), one laboratory |

The first three are what the lowered family says: the compound gone, the amount still changed, the response to the
receptor's own agonist changed in the same direction as the amount, both relaxing over days. The human
beta-adrenoceptor study has all of it in one experiment. The fourth is not what the lowered family says. The amount
there was *lowered* by the treatment, and after stopping it does not relax up to control: it passes through and
overshoots. A lowered reading that holds the adapted amount would predict a reduced benzodiazepine site after
stopping, the opposite of what was found at day 4. One slow state cannot pass through its set point (2.4), so that
finding, if it stands, needs a second.

### 6.2 The labels (counted 5 December 2026 on the raw SIDER 4.1 file; not on any evidence table)

`receptor_plasticity_design_2026-12-05_sider_terms_by_entry_receptor.py`, output beside it. Admitted compounds of
`configs/centrally_acting_drugs.csv` (110; 109 with any SIDER side effect), by the receptor class they list, with
a term naming a withdrawal or rebound (the six preferred terms in the output; "neonatal" terms left out). A
compound with several targets is counted in each class.

| entry class | admitted | withdrawal or rebound term | tardive dyskinesia | an adaptive edge with a sourced sign? |
| --- | --- | --- | --- | --- |
| DRD2 | 19 | 5 | 16 | yes |
| HTR2A | 16 | 7 | 13 | no (3.2) |
| GABA_A subunit | 10 (9 in SIDER) | 5 | 0 | no (number disputed) |
| OPRM1 | 8 | 8 | 0 | for blockade only |
| ADRB1 or ADRB2 | 4 | 0 | 0 | yes |
| SLC6A4 | 4 | 0 | 2 | not a homeostatic one |
| HTR1A | 4 | 0 | 1 | no |
| ADRA2A to C | 3 | 3 | 0 | no (below two sources) |
| ADORA1 or ADORA2A | 2 | 0 | 0 | no (disputed) |
| CHRNA4 or CHRNB2 | 1 | 1 | 0 | not a homeostatic one |

### 6.3 What the counts allow

**In principle, yes: the lowered reading is a prediction about withdrawal and nothing else in the model is.** **On
the labels held today, no test with any power, for four reasons.**

1. *The classes with labels and the classes with a sourced edge barely meet.* The two classes whose every admitted
   compound carries a term (OPRM1, 8 of 8; alpha-2, 3 of 3) have no sourced homeostatic edge for what those
   compounds do: the opioid compounds are agonists but for one, and the sources read measure the rise under an
   antagonist; alpha-2 is below the two-source rule. A fit that reproduced those labels through an adaptive edge
   would be reproducing them through an edge the evidence does not support. The class with the best human
   measurement of the withdrawal state, the beta-adrenoceptor, has **0 of 4** compounds with a term (metoprolol,
   oxprenolol, pindolol, propranolol). So the one place the mechanism is measured in man would score, on these
   labels, as four false predictions. Whether SIDER records the state after stopping a beta-blocker under terms the
   name pattern does not catch was not checked.
2. *The classes are small.* 19, 16, 10, 8, 4, 4, 4, 3, 2, 1, and DRD2 and HTR2A share most of their members (the
   antipsychotics), so 5 of 19 and 7 of 16 are not two tests. One class, DRD2, has both a sourced edge and
   compounds on both sides of the label.
3. *A withdrawal term is a syndrome, not a construct.* As the item 11 record says (its Q6), scoring a reading on
   "Drug withdrawal syndrome" needs the term tied to the constructs the syndrome consists of, a crosswalk decision
   not taken. The eight opioid compounds and the five GABA_A compounds carry the same term for different states.
4. *Two of the lists hold compounds whose term describes someone else's adaptation.* Naltrexone (OPRM1) and
   flumazenil (GABA_A) are antagonists; the withdrawal on their labels is precipitated in a person adapted to
   another compound. The lowered family reads one compound's own history and cannot express that. It is the
   registered limitation of item 40 (5), "a state only another history reaches".

And the SLC6A4 class of the configuration file holds no selective serotonin reuptake inhibitor (its four admitted
rows are amoxapine, trazodone, vilazodone and one the file's own field names "Lu"), so the transporter case of 2.5
cannot be tried on it at all.

**Tardive dyskinesia is not the test either.** 16 of the 19 DRD2 compounds carry the term, so within the class it
barely varies. The disorder appears after months where the number rises within one to two weeks (2.6; Muller and
Seeman 1978: "a single dose of a neuroleptic can elicit dopaminergic supersensitivity in animals. On the other
hand, the clinical syndrome of tardive dyskinesia takes many months of years to develop"). And in the one human
post-mortem series read, binding showed "no difference ... between patients with and without movement disorders
(tardive dyskinesia or extrapyramidal symptoms)" (Kornhuber et al. 1989). Silvestri et al. 2000 point the other
way for one patient. So receptor number is at most a necessary background to the disorder and does not mark who
has it; a design built on number should not be judged by it.

### 6.4 The tests that are available

In the order they could be run, none needing a label:

1. **Signs at the node.** With the D2 edge in: more D2 amount and less net deficit in the adapted reading than the
   acute one; D2 signalling above rest in the fully lowered reading. With the beta edge in: the same under a
   blocker, and the reverse under a compound that raises norepinephrine, which reaches the receptor only through
   propagation. The second is the sharper check, because an entry-driven design fails it.
2. **Sizes at the node, D2 only.** The adapted amount at an input equal to 80 per cent blockade within 1.20 to 1.40;
   signalling there -0.76 to -0.72 under the product.
3. **Time courses are not testable** (the model holds no time), but the *ordering* is: the adapted amount is
   reached in days (2.6), so a label observed at a trial's six-week endpoint is at the adapted plateau and a
   first-dose effect at the acute one.

A test on labels becomes possible with (i) the crosswalk of the item 11 record's Q6, (ii) the entry table of the
built graph in place of the configuration stand-in, and (iii) either more classes with sourced edges or the
decision to test on DRD2 alone, which is 19 compounds.

---

## 7. Saturation (decision 9.81, amendment item 37f) and the re-formed modules (decision 9.158)

### 7.1 Saturation

Nothing in 37f is built; 9.157 builds the root-finder first, on the linear encoder. So there are two encoders to
fit, in order.

**On the linear encoder as built (the first build of 9.157).** The map is a contraction with one fixed point, and
a product of two states inside it "has no 1-Lipschitz bound, so uniqueness is no longer guaranteed" (row 9.81, the
review's point (ii)). The amount therefore cannot be a free state multiplying another inside one solve. It can be
read from one solve and held in the next, which is the two-pass gate. With the gate read from the acute state the
measured size is reproduced in two passes if the exponent is the one measured against the acute blockade (3.1);
iterating the passes to self-consistency takes about six for three figures (the script's part 4) and is not needed.

**Under 37f.** Five points.

1. *The floor.* 37f (2) puts a floor at -1. The product respects it by construction: (1 + a)(1 - b)(1 + x) - 1 is
   never below -1 for an amount, a free share and a transmitter level that are each non-negative. The sum does not
   (4.2), and the floor would then clip it, which hides the error instead of removing it.
2. *The order of operations.* The review's point (3): "Saturation belongs to the edge, not the node": the binding
   step saturates, ligand by ligand. The amount multiplies what comes out of that step. So the receptor node's
   level is amount times the saturating occupancy function of its ligands, and the gate sits *outside* the
   saturation. Put inside it, a raised amount would be read as more ligand and would itself saturate.
3. *The headroom moves with the amount.* 37g gives D2 "a headroom of 8.1 with bounds 3.8 and 11.5". If the
   headroom is the ceiling of signalling over rest, a population 35 per cent larger has a ceiling of
   (1.35)(9.1) - 1 = 11.3 (the script's part 8), at the edge of the registered bounds. For a blocker this never
   binds: the lowered state is +0.35, far below any ceiling. It binds for an agonist or a releasing compound after
   the amount has *fallen*: the ceiling falls with it, which is tolerance at the top of the range, and a design
   that left the headroom fixed would miss exactly that. So the sourced headroom has to be read as the headroom of
   the resting amount, and scaled.
4. *The contraction is already gone, and a homeostatic product loop does not need it.* 37f (5) removes the gain
   clamp and item 40 accepts several steady states, folds and oscillations. Under that encoder the amount can be a
   state inside the solve. For the homeostatic sign this is benign: the loop amount = signalling^(-kappa),
   signalling = amount times drive, has the single solution signalling = drive^(1 / (1 + kappa)), monotone in the
   drive. Then the three families are the item 11 record's clamps (amount at rest; free; amount at its adapted
   value) and no gate from an earlier pass is needed. **A non-homeostatic edge is a positive loop**: an inhibitor
   that removes its own transporter deepens its own effect, and an agonist that raises its receptor's number
   raises its own signal. With saturation a positive loop can have a fold, which item 40 keeps and flags. Each
   such edge adds to the positive-feedback cycle count item 40 (7) owes before the build.
5. *The ramp.* Item 40 reads steady states at levels k / N of the full exposure. In the adapted family the amount
   adapts at each level; with a threshold in the drive (2.7) it stays at rest through the low levels and moves
   only near the top. The lowered family starts from the top level's amount and steps down, so it has as many
   states as the ramp has levels and one more if zero exposure is read; whether that last state counts as "rest",
   which is not read (9.153), is the item 11 record's Q5. It is not rest: it differs from rest by a at every
   adapted receptor, and it is the state of 6.1.

**Cost.** In the lowered family the held amounts depend on the parameters through the adapted solve, so a gradient
through a lowered reading chains two implicit solves, as the item 11 record notes. With the two-pass gate on the
linear encoder the adapted family has the same chain (the gate depends on the first pass). Neither is measured.

### 7.2 The re-formed modules

Row 9.158 forms modules from each node's profile of responses across training perturbations. Five points.

1. *The amount has to be a node to be in a module at all.* A gate that is only a factor has no response and no
   profile. This is the main reason section 9 keeps design 2's node and does not recommend design 1 alone.
2. *Where it would be grown.* Under 9.158 (8), "a node that falls when its neighbour rises counts as similar". In
   the adapted family the amount is a function of its receptor's state, so its profile is the receptor's, flipped,
   and it would join the receptor's module at once. The item 11 record counts this as a help: the loop becomes one
   module.
3. *The sign fixed for the epoch can work against it.* Under (17) a member's value "is multiplied by the sign (8)
   gives it against the module's centroid, fixed for the epoch, so that members moving in opposite directions add
   rather than cancel". In the adapted state the receptor is below rest and the amount above it, so the amount is
   flipped and the two add. In the lowered state both are above rest (the receptor at +a because the amount is at
   +a), and with the same flip they *cancel* in any weighted mean. So a module holding the receptor and its amount
   would read the withdrawal state as near nothing, unless the attention of (18) puts its weight on one of them.
   This follows from the rulings as written; whether it happens in a fit is for a planted check, not asserted here.
   It does not arise while the lowered family is only reported beside the prediction, since that family then
   forms no profile column and the head's reading of it is not scored.
4. *Reach.* A member is reached when its response exceeds 1e-10 (9.158 (3)). A smooth law such as a power law
   moves the amount node, by a minute quantity, for every perturbation whose field touches the receptor at all, so
   it is reached wherever the receptor is. A threshold law leaves it unreached below the threshold. Under either,
   the amount node's reached set is its receptor's or a subset of it.
5. *Columns.* More families mean more columns for a compound's profile only where a symptom's maximum falls in
   them (9.158 (5)), and the columns of one compound's families are strongly correlated, which bears on the
   correction of (10)'s floor that 9.161 (g) holds. The item 11 record's section 6.5 has the arithmetic and this
   pass has nothing to add to it.

---

## 8. The graph count owed

**Nothing was measured on a graph.** No built graph and no `data/processed` directory exists on this container. A
count on an earlier graph would be history and not evidence about the current one (decision 9.82), so none is
substituted. The counts quoted in sections 1 and 5 are from a configuration file and from earlier records, each
named with its graph and date where it has one. What a session with the v5 rebuild would measure, and what each
measurement would decide:

| measurement, reported with the graph directory and date | what it decides |
| --- | --- |
| 1. For each adapting receptor gene: whether a compound's entry node (`PROTEIN:<gene>`) and the receptor's activation node (`RCPT_<gene>`) are one state, two joined by an edge, or unconnected; and whether an `RCPT_` node exists at all (the module's docstring describes the *presynaptic* receptor genes). | Where the gate and the adaptive edge attach. If the entry node is not the node the transmitter acts on, a compound's blockade and the transmitter never meet at one state, and no design here can form their product. |
| 2. Whether the gene node feeding a receptor can serve as the amount node: what else it feeds, and whether a gene perturbation seeds it. | One node or two (3.2). If the gene node fans out to other states, an adaptive edge into it would move them too. |
| 3. The entry table: how many compound perturbations enter at each receptor with a sourced edge, in place of the configuration stand-in of 5.2. | How many compounds the design touches by entry. |
| 4. For each such receptor: how many perturbations, compound and gene, reach it by propagation without entering at it, and with what size of response. | How many predictions change beyond the entry compounds. This is the count that separates an activity-driven design from an entry term (design 3 changes none of them). |
| 5. The size of the acute deviation at each adapting receptor for each compound, once the seed is an occupancy (37h, 37k). | Whether a threshold between 60 and 80 per cent blockade would fire for any compound, or for all; and whether the deviations are large enough for product and sum to differ (4.1). |
| 6. The cycles through each proposed adaptive edge, with the product of their signs. | The count item 40 (7) owes ("the positive-feedback cycle count on the v5 rebuild"), with the new edges in; and the item 11 record's count 3, the number of plateau families a compound can have. |
| 7. The existing kinase and arrestin edges into receptor genes, by sign. | An earlier review found 94 of 116 signed as activating (14 October 2026, `graph_full_neuronal`; history). If v5 still holds them so, each is a fast loop of the wrong sign beside the slow one this item adds, and it should be settled first. |
| 8. Row 9.81's count 2 for the gate: "per candidate operator, the (perturbation, node) pairs at which it fires". | Whether the gate is a robustness reading on a handful of pairs or a change to the tested model. |
| 9. At the nodes downstream of D2 that the tardive dyskinesia and parkinsonism constructs read: the sign of the response in the acute, adapted and lowered readings. | Whether the lowered reading separates the two constructs at all, which is the question that raised 9.118. |

Measurement 1 comes first: it can be answered by reading the built edge table and decides whether the rest are
worth taking.

---

## 9. Recommendation

For the owner to rule on; nothing here is decided, and each numbered part is its own decision.

### 9.1 What is recommended

**A receptor-amount node, driven by a curated slow edge from the receptor's own propagated activity, and acting on
the receptor as a product: the added edge the graph's receptor nodes already have, plus a gain on the receptor's
other rows read from the amount.** It is design 2's object with design 1's device, and neither alone.

1. **The object: an amount node for each receptor with a sourced edge.** Because amount is a quantity with a
   production and a loss, the change was measured to come through production (2.6), and a node is the only form the
   head, a module or a gene perturbation can reach (3.2, 7.2).
2. **The drive: the receptor node's propagated state, not the compound's occupancy.** Because the cases that
   separate the two say so (3.3): depletion, denervation, and a compound that changes a receptor it does not bind.
3. **The action: the product.** Because at the blockades where these compounds work the sum overstates the
   adaptation five times and the row gain alone has the wrong sign (3.1, 4.2). On the linear encoder as built this
   is a two-pass gate, the amount read from the acute solve and held; under 37f the amount can be a state inside
   the solve (7.1). If the owner holds the state to be logarithmic, the product is the sum and part 3 falls away
   (4.4); that is a question to settle first.
4. **Edges now: two.** `DRD2` and the beta-adrenoceptors, both homeostatic, both with the sign from several
   sources and the drive separated from binding. Mu and delta opioid for blockade is a third candidate whose drive
   is not separated. No edge for 5-HT2A, the GABA_A site, the adenosine receptors, the nicotinic site or the
   transporters: the first and the last three do not follow the homeostatic sign, and the other two are disputed.
   Each of those is its own decision, and for the binding-driven ones the candidate form is an entry term (3.3).
5. **The size.** One exponent for the relation, learned inside D2's bounds under 37g, 0.11 to 0.21 as measured
   against the acute blockade, soft because the study is in the cat; shared with the beta edge as a marked
   extrapolation (5.3). The threshold the cat study shows between 60 and 80 per cent occupancy is recorded and not
   built: it rests on one study with two points.
6. **The default: no adaptive edge, the amount at rest, the target listed as unmeasured** (5.3).
7. **The order.** (i) Measurement 1 of section 8, on the built graph: without it nothing attaches. (ii) A planted
   network, as the item 11 record's step 4 asks, with one homeostatic loop, checking the three families' signs and
   sizes against 6.4, the floor, and the cancellation of 7.2 (3). (iii) The label-free checks of 6.4 on the graph.
   (iv) Only then the families' place in the prediction, which is the item 11 record's recommendation and Q2 and
   Q3, not this record's.

### 9.2 What it rests on, and how far each support goes

| part | rests on | how far it goes |
| --- | --- | --- |
| the amount as a produced quantity | Neve et al. 1985; Zou et al. 1996 (two laboratories, one method family, rat striatum) | D2 only; abstracts; the model form is also Norman et al. 1987's, whose numbers were not read |
| the drive is signalling | Wolfe et al. 1978 (beta); Norman 1987, Leff 1984, Neve 1985 (D2) | two receptors. For every other receptor the drive is not separated from binding in what was read |
| the product | arithmetic under the fractional reading of 37f (2); no experiment read measures signalling under blockade with a raised amount | an identity if the reading holds, and nothing if the state is logarithmic |
| the sizes | 20 to 40 per cent, four studies; against its drive, Ginovart et al. 2009 alone | one receptor, one study for the exponent |
| slow | time constants of 7 to 13 days by turnover (two laboratories for D2) | rat; in man, binding normal by three months and "a slower reduction of Bmax" than of affinity (Kornhuber et al. 1989) is all that was read |
| the default | 3 of 8 classes read non-homeostatic, 2 disputed | a sample chosen by the literature, not an estimate |

It rests on **no measurement on any graph**, and on no fit. Whether it changes a single prediction depends on
section 8's measurements 3 to 5.

### 9.3 The justification the modelling rule asks for

Each place the recommendation is not the version closest to physiology, and why:

- *A steady state in place of a time course.* The amount has measured rates for D2 (2.6), so here, unlike most of
  the graph, a kinetic node could be sourced. It is not recommended because the readings the item 11 record
  defines are steady states of the amount and do not depend on the rate, and no label carries a time to read a
  rate against. The rate is used for one thing, the slow marking.
- *One exponent in place of a threshold.* The measured form is a threshold. It is one study; the exponent form
  over-states adaptation at moderate blockade, by a rise of 19 per cent at 60 per cent occupancy where none was
  found. An evidence reason, not a numerical one, and the bias is in a stated direction.
- *Number in place of the whole adaptation.* The node is bounded by number, which has two or more sources. The
  change of affinity state would raise the exponent to 0.54 to 0.80 (this pass's arithmetic from one laboratory's
  figures, 4.5), and uncoupling at GABA_A is not number at all. So the node under-states adaptation at D2 and
  holds none of it at GABA_A. The alternative, for the owner, is to name the node the *functional* amount and widen
  D2's soft upper bound to 0.80 on that one source.
- *A two-pass gate in place of a self-consistent amount*, on the linear encoder only. This one is a numerical
  reason: the contraction. Its justification is that with the exponent defined against the acute state the two
  passes reproduce the measured amount exactly at the measured point (3.1), and that it is replaced by the
  in-solve state when 37f is built.
- *One slow state a receptor.* It cannot pass through its set point, so it cannot hold the overshoot after
  stopping that one laboratory reports for the benzodiazepine site (2.4). No edge is proposed there.
- *No edge by default.* 5.3.

### 9.4 Known limits, in one place

1. Two receptors. Everything else is unmeasured, disputed, or of a sign the design does not hold.
2. Number is a small part of the adaptation where it is measured against function (4.5), and under the product it
   restores 5 to 10 per cent of an 80 per cent blockade. So the adapted reading will differ little from the acute
   one at the receptor. What the design adds is almost wholly the lowered reading.
3. With number alone the lowered reading puts D2 signalling above rest only below about a quarter blockade (2.7):
   it speaks to stopping, not to reducing.
4. It is not a model of tardive dyskinesia (6.3), and no label held today tests it with power (6.3).
5. It needs the entry node and the transmitter's node to be one state (section 8, measurement 1), and it needs an
   input in occupancy units for its sizes to mean what 2.7 says (37h, 37k, not built).
6. The amount, in the adapted family, is a function of its receptor for every compound (3.2).
7. A compound that leaves the body no faster than the amount relaxes never visits the lowered plateau (2.6).
8. Under 9.158 a module holding receptor and amount may cancel in the lowered state (7.2 (3)).

### 9.5 Questions for the owner

Each is its own decision; none is ruled here.

- **R1.** The direction: the combination of 9.1, or one of designs 1 to 3 alone, or none (the item 11 record's
  design A).
- **R2.** The coordinate at a receptor node: a fraction of rest, as 37f (2)'s floor implies, or a logarithm, as the
  item 11 record's derivation uses (4.4). Parts 3 and 5 of 9.1 depend on it.
- **R3.** Which edges: `DRD2` and the beta-adrenoceptors (recommended); whether mu and delta opioid enter on
  antagonist evidence alone.
- **R4.** Whether the node stands for number (bounds 0.11 to 0.21) or functional amount (upper bound 0.80, one
  laboratory).
- **R5.** One exponent or a threshold.
- **R6.** The default for an unmeasured target: no edge (recommended), a homeostatic default, or a learned one.
- **R7.** Whether the beta edge borrows D2's exponent or waits for its own drive to be sourced.
- **R8.** Whether the binding-driven cases (5-HT2A, the transporters, the nicotinic site) are taken up as entry
  terms, one decision each, or left as a stated limit.
- **R9.** That section 8's measurement 1 is taken on the v5 rebuild before anything is built.

---

## 10. Where this record and the item 11 record differ

The two agree on the frame: no time axis, steady states, three families, the amount as the slow state, gene
perturbations read adapted only, and the limit that a homeostatic loop does not overshoot while exposure is held.
They differ on eight points. Each quotation is from
`docs/records/2026-12/chronic_exposure_design_2026-12-05.md` as it stands on `main`.

1. **The coordinate.** It: "In the logarithmic coordinates the linear-response encoder is written in, that model is
   a two-edge signed loop, exactly linear." This record: 37f (2)'s floor at -1 is the floor of a fraction, not of a
   logarithm, so under the registered direction the loop is a product and the two-edge loop is its linearisation
   near rest (4.4). The item 11 record does note that under 37f "the two are no longer additive near the floor";
   this record's point is that the antipsychotic rows sit there, so the exception is the main case.
2. **Parameters and passes.** It: the design "costs no parameters beyond item 12's edges and up to three times the
   solves". Under the product on the linear encoder the adapted family needs the first solve as well (the gate),
   and what it adds beside the edge's gain is the gate itself, an operator to be counted under row 9.81's count 2.
3. **Where the sign flips.** It: plateau readings "separate tardive dyskinesia from parkinsonism by the *lowered*
   reading (where the sign at the receptor flips), which fits the clinical facts that a dose increase masks tardive
   dyskinesia and a dose reduction worsens it". With the measured rise in number and the product, the sign at D2
   flips only below a blockade of 17 to 29 per cent (2.7), so a *reduction* that leaves most receptors blocked does
   not flip it. It flips at about 60 per cent only if the change of affinity state is counted, which has one source
   (4.5). The fully withdrawn state agrees in both records.
4. **How slow.** It: "A relation is marked *slow* when it stands for an adaptive process that takes weeks", and "a
   receptor adaptation that takes weeks is mid-course at a 6 to 8 week trial endpoint, so the trial's `relieves`
   labels are observed between the acute and adapted plateaux". The turnover measurements give a time constant of
   about 8 days for D2 and 7 to 13 for two 5-HT1 subtypes, and the adaptation studies agree (5 to 7 days, day 8,
   day 7, 3 days; 2.6). A step with that constant is 96 to 97 per cent complete at 4 weeks and more than 99 per cent at 6
   (the script's part 10). So for receptor number a six-week endpoint is at the adapted plateau, and the place a
   label falls between plateaux is the first one to two weeks. The measurements are in the rat; the human data
   read give only "within 2 weeks" for affinity and slower for number.
5. **Sourcing the whole adaptation.** It asks this pass "that it source the adaptation as a whole (number and
   coupling), since number alone is a small share". This record agrees on the share and could not do it to the
   two-source standard: the coupling sizes for D2 are one laboratory's, and for GABA_A the review that holds
   uncoupling best supported gives no size that could bound an edge. So it sources number, says so, and puts the
   wider reading to the owner as R4.
6. **One sign for every adaptive relation.** Its design C treats item 12's edges as negative loops throughout
   (its limit (3): "every compound with an adaptive loop gains predicted symptoms of the opposite sign from its
   lowered reading"). Three of the eight receptor classes read here do not adapt that way. For the transporters the
   lowered reading is of the *same* sign as the exposure (transport still reduced after stopping), and for 5-HT2A no
   signed loop from activity fits. The item 11 record's table does hold positive slow loops, under sensitisation;
   the point is that which receptors are which is not known in advance and for most is not known at all.
7. **Tardive dyskinesia as the proving case.** Its order of work tests the families on "Tardive dyskinesia against
   parkinsonism for the same compounds". It lists the limits itself (its 9.4, points 1, 2 and 8). This record adds
   two findings it did not have: binding did not differ between patients with and without movement disorders in the
   one post-mortem series read (Kornhuber et al. 1989), and 16 of the 19 DRD2 compounds of the stand-in list carry
   the term, so it barely varies within the class (6.3). The withdrawal state has direct measurements (6.1) and is
   the better first target, with no label needed.
8. **The module.** It: "the loop's nodes would co-activate across families and be grown into one module, which is
   the unit one would want". Grown, yes; but under 9.158 (17) the sign each member takes is fixed for the epoch, and
   receptor and amount move oppositely in the adapted state and together in the lowered one, so pooled with one
   sign they add in the first and cancel in the second (7.2 (3)). To be checked on a planted network.

One further thing neither record's design holds: the overshoot above control after stopping that Miller et al.
1988 report for the benzodiazepine site. The item 11 record's lowered plateau relaxes to rest; so does this one's.

---

## 11. Sources, how each was read, refusals

### 11.1 The sources

Read 5 December 2026. Each abstract was read through the PubMed connector, and each record's bibliographic fields
were then confirmed against its Europe PMC core record, fetched with `experiments/read_public_page.py` from
`www.ebi.ac.uk/europepmc/webservices/rest/search` and saved in
`data/raw/public_pages/receptor_plasticity_2026-12-05/` of the main checkout (not committed) with its address, time
and SHA-256 in a `.json` file beside it. 42 records, each with a hit count of 1; authors, journal, year, volume,
issue and pages agree with PubMed for all. Europe PMC gives a DOI where PubMed gave none for the eight papers in
the *Journal of Pharmacology and Experimental Therapeutics* and for Pinto and Battaglia 1994 (DOIs registered
later by the publisher); neither holds one for Buckholtz et al. 1990 or Zou et al. 1996. Two full texts were read
and saved, both open access in Europe PMC's XML service. Every quotation in sections 2 to 10 from these sources was
matched by script against the saved abstract or full text.

Every source is a journal article and none is a preprint. One, Hamilton et al. 1990, is in a journal supplement
whose review status is not stated where it was read; it is cited only beside Cerrito and Preziosi 1985 and nothing
rests on it (the rule of 2 December 2026).

| source | PMID | PMCID | DOI (Europe PMC) | used in | how read | Europe PMC record |
| --- | --- | --- | --- | --- | --- | --- |
| Ginovart et al. 2009, *Neuropsychopharmacology* 34(3):662-671 | 18688210 |  | 10.1038/npp.2008.116 | 2.1 | abstract | `3af803cbb2a7834c.txt` |
| Muller and Seeman 1978, *Psychopharmacology (Berl)* 60(1):1-11 | 32574 |  | 10.1007/bf00429171 | 2.1 | abstract | `23158b3dc7e6477d.txt` |
| Tadokoro et al. 2012, *Schizophr Bull* 38(5):1012-1020 | 21402722 | PMC3446226 | 10.1093/schbul/sbr006 | 2.1, 3.3 | FULL TEXT, Europe PMC XML of PMC3446226, saved `632eca97d03fe595.txt` | `9014fcde5222d680.txt` |
| Kornhuber et al. 1989, *J Neural Transm* 75(1):1-10 | 2563750 |  | 10.1007/bf01250639 | 2.1, 6.3 | abstract | `d57746f19e48e855.txt` |
| Norman et al. 1987, *J Neurosci* 7(5):1484-1491 | 2952771 | PMC6568818 | 10.1523/jneurosci.07-05-01484.1987 | 2.1, 2.6 | abstract; full text refused or not served by every route tried (11.2) | `84a13b70af08e5b5.txt` |
| Leff et al. 1984, *Proc Natl Acad Sci U S A* 81(12):3910-3914 | 6587399 | PMC345332 | 10.1073/pnas.81.12.3910 | 2.6 | abstract; full text not served (11.2) | `65432e228da0fe78.txt` |
| Neve et al. 1985, *Brain Res* 329(1-2):225-231 | 3156659 |  | 10.1016/0006-8993(85)90528-1 | 2.6 | abstract | `3881c01bf5e4bdf8.txt` |
| Zou et al. 1996, *Zhongguo Yao Li Xue Bao* 17(6):485-489 | 9863137 |  | none | 2.6 | abstract | `8c016b526c5dcc2f.txt` |
| Dewar et al. 1997, *Neurochem Int* 30(6):613-621 | 9153003 |  | 10.1016/s0197-0186(96)00069-1 | 2.6 | abstract | `fd32c2711e336f02.txt` |
| Fuxe et al. 1987, *Neurosci Lett* 81(1-2):183-187 | 3320818 |  | 10.1016/0304-3940(87)90362-4 | 2.6 | abstract | `bc1fda6c9588a831.txt` |
| Peroutka and Snyder 1980, *Science* 210(4465):88-90 | 6251550 |  | 10.1126/science.6251550 | 2.2 | abstract | `f35b5b1ea210cdcf.txt` |
| Meyer et al. 2001, *Am J Psychiatry* 158(1):78-85 | 11136637 |  | 10.1176/appi.ajp.158.1.78 | 2.2 | abstract | `08497a5d523b7d99.txt` |
| Yatham et al. 1999, *Arch Gen Psychiatry* 56(8):705-711 | 10435604 |  | 10.1001/archpsyc.56.8.705 | 2.2 | abstract | `a5395b32efcb7e3e.txt` |
| Buckholtz et al. 1990, *Neuropsychopharmacology* 3(2):137-148 | 1969270 |  | none | 2.2, 5.2 | abstract | `dda7779ab01cf246.txt` |
| Gray and Roth 2001, *Brain Res Bull* 56(5):441-451 | 11750789 |  | 10.1016/s0361-9230(01)00623-2 | 2.2, 3.3 | abstract | `7b8bd38407a77b01.txt` |
| Battaglia et al. 1986, *J Neurochem* 46(2):589-593 | 2934516 |  | 10.1111/j.1471-4159.1986.tb13008.x | 2.2, 2.6 | abstract | `58685d9dfd7a4ac7.txt` |
| Pinto and Battaglia 1994, *Mol Pharmacol* 46(6):1111-1119 | 7808431 |  | 10.1016/s0026-895x(25)09858-x | 2.6 | abstract | `33f3a8cede0b2af5.txt` |
| Wolfe et al. 1978, *J Pharmacol Exp Ther* 207(2):446-457 | 213556 |  | 10.1016/s0022-3565(25)31441-2 | 2.3, 3.3 | abstract | `f0d69974c6cd51fa.txt` |
| Bergstrom and Kellar 1979, *J Pharmacol Exp Ther* 209(2):256-261 | 220405 |  | 10.1016/s0022-3565(25)31650-2 | 2.2, 2.3 | abstract | `1c751c1ea58618f8.txt` |
| Aarons et al. 1980, *J Clin Invest* 65(5):949-957 | 6102572 | PMC371424 | 10.1172/jci109781 | 2.3, 6.1 | abstract | `00f8cf773714ad89.txt` |
| Bristow et al. 1982, *N Engl J Med* 307(4):205-211 | 6283349 |  | 10.1056/nejm198207223070401 | 2.3 | abstract | `6b7ed71f490d6d1c.txt` |
| Banerjee et al. 1977, *Nature* 268(5619):455-456 | 197419 |  | 10.1038/268455a0 | 2.3 | NO ABSTRACT in PubMed or Europe PMC; title only; nothing quoted | `5734a2c7c85ca08d.txt` |
| Glaubiger and Lefkowitz 1977, *Biochem Biophys Res Commun* 78(2):720-725 | 199185 |  | 10.1016/0006-291x(77)90238-8 | 2.3 | NO ABSTRACT in PubMed or Europe PMC; title only; nothing quoted | `d631001cf88d10c7.txt` |
| Miller et al. 1988, *J Pharmacol Exp Ther* 246(1):170-176 | 2839660 |  | 10.1016/s0022-3565(25)20998-3 | 2.4 | abstract | `536470849753b606.txt` |
| Miller et al. 1988, *J Pharmacol Exp Ther* 246(1):177-182 | 2455789 |  | 10.1016/s0022-3565(25)20999-5 | 2.4, 6.1 | abstract | `a01760214dc0940f.txt` |
| Gallager et al. 1984, *Nature* 308(5954):74-77 | 6322004 |  | 10.1038/308074a0 | 2.4 | abstract | `a5058d3ff95bc004.txt` |
| Vinkers and Olivier 2012, *Adv Pharmacol Sci* 2012:416864 | 22536226 | PMC3321276 | 10.1155/2012/416864 | 2.4 | FULL TEXT, Europe PMC XML of PMC3321276, saved `bda6307e1b2eb505.txt` | `8a4557e70d57317c.txt` |
| Tempel et al. 1985, *J Pharmacol Exp Ther* 232(2):439-444 | 2982011 |  | 10.1016/s0022-3565(25)20595-x | 2.5, 6.1 | abstract | `a509627320f13277.txt` |
| Yoburn et al. 1986, *J Pharmacol Exp Ther* 239(1):132-135 | 3020228 |  | 10.1016/s0022-3565(25)23908-8 | 2.5, 6.1 | abstract | `035aa24e916e83cf.txt` |
| Williams et al. 2013, *Pharmacol Rev* 65(1):223-254 | 23321159 | PMC3565916 | 10.1124/pr.112.005942 | 2.5 | abstract | `3b7b58a02573e4a7.txt` |
| Benmansour et al. 1999, *J Neurosci* 19(23):10494-10501 | 10575045 | PMC6782424 | 10.1523/jneurosci.19-23-10494.1999 | 2.5 | abstract | `b4256015f04c65c6.txt` |
| Piñeyro et al. 1994, *J Neurosci* 14(5 Pt 2):3036-3047 | 8182457 | PMC6577511 | 10.1523/jneurosci.14-05-03036.1994 | 2.5 | abstract | `af4c3222e9226c22.txt` |
| Benmansour et al. 2004, *Biol Psychiatry* 55(3):313-316 | 14744474 |  | 10.1016/s0006-3223(03)00676-0 | 2.5 | abstract | `dc164426adf722de.txt` |
| Benwell et al. 1988, *J Neurochem* 50(4):1243-1247 | 3346676 |  | 10.1111/j.1471-4159.1988.tb10600.x | 2.5 | abstract | `cf0ec4e855c6ff65.txt` |
| Perry et al. 1999, *J Pharmacol Exp Ther* 289(3):1545-1552 | 10336551 |  | 10.1016/s0022-3565(24)38304-1 | 2.5 | abstract | `3e8d2bc5418dd651.txt` |
| Shi and Daly 1999, *Cell Mol Neurobiol* 19(6):719-732 | 10456233 | PMC11545639 | 10.1023/a:1006901005925 | 2.5 | abstract | `52c27b19302a4860.txt` |
| Chou et al. 1985, *Life Sci* 36(24):2347-2358 | 2989634 |  | 10.1016/0024-3205(85)90325-x | 2.5 | abstract | `0b1885138940d704.txt` |
| Green and Stiles 1986, *J Clin Invest* 77(1):222-227 | 3003150 | PMC423330 | 10.1172/jci112280 | 2.5, 3.3 | abstract | `586cd72a9b2185c1.txt` |
| Holtzman et al. 1991, *J Pharmacol Exp Ther* 256(1):62-68 | 1846425 |  | 10.1016/s0022-3565(25)23061-0 | 2.5 | abstract | `2591a04d7c0a769b.txt` |
| Hansen et al. 2022, *Nat Neurosci* 25(11):1569-1581 | 36303070 | PMC9630096 | 10.1038/s41593-022-01186-3 | 5.1 | abstract | `a5f9e041f10738f7.txt` |
| Hamilton et al. 1990, *Br J Clin Pharmacol* 30 Suppl 1:131S-134S | 2176517 | PMC1368114 | 10.1111/j.1365-2125.1990.tb05484.x | 5.2 | abstract | `66bfaa066bcc6473.txt` |
| Cerrito and Preziosi 1985, *J Neurosci Res* 14(4):423-431 | 2867226 |  | 10.1002/jnr.490140405 | 5.2 | abstract | `ba41dea2492830c5.txt` |

### 11.2 Refusals and routes that did not serve

- **Norman, Battaglia and Creese 1987 (PMC6568818) and Leff, Gariano and Creese 1984 (PMC345332), full text.** The
  PubMed connector's full-text tool: "PMC sent no full text", twice for each. Europe PMC `fullTextXML`: HTTP 500 for
  both (Europe PMC lists neither as open access). `europepmc.org/articles/<id>?pdf=render`: disallowed by the
  site's robots file, left unread. `www.jneurosci.org/content/jneuro/7/5/1484.full.pdf`: HTTP 403, a refusal,
  respected. So their own rate constants were not read. Under the rule that a failed source is not a finished
  search, the D2 turnover was sought elsewhere and found in two independent abstracts (Neve et al. 1985; Zou et al.
  1996), which are the sources of the value. For the owner to open, if their numbers are wanted:
  `https://www.jneurosci.org/content/7/5/1484` and `https://www.pnas.org/doi/10.1073/pnas.81.12.3910`.
- **Banerjee et al. 1977 and Glaubiger and Lefkowitz 1977.** Neither PubMed nor Europe PMC holds an abstract.
  Nothing is quoted from them; the two directions at the beta-adrenoceptor rest on Wolfe et al. 1978 and Aarons et
  al. 1980.
- No permission request was left unanswered, and no page was read past a refusal.

### 11.3 Quoted from the item 11 record and not re-read

Burt, Creese and Snyder 1977 (held as `burt1977antischizophrenic`); Samaha et al. 2007; Silvestri et al. 2000;
Turrone et al. 2003 and 2005; Takeuchi, Mori and Tsutsumi 2022; Ward and Citrome 2018; Gabrielsson and Peletier
2008. Each is marked where it appears. The item 11 record's section 11 says how each was read, and its section 12
proposes their bibliography entries, which are not repeated in section 12 here.

### 11.4 Read and not used

Levesque and Di Paolo 1991 (PMID 1674586; no D2 number in the abstract); Gullapalli and Ramarao 2002 (PMID
12242088; calcium channels); Gould et al. 2007 (PMID 16650830; the laboratory of Benmansour 1999); Pilc 1987 (PMID
2847126; a review). No Europe PMC record was saved for them and none is proposed for the bibliography.

### 11.5 Repository documents read

`docs/open_decisions.md` rows 9.81, 9.110, 9.118, 9.153, 9.157, 9.158; `docs/preregistration.md` items 37f, 37g and
40; `docs/exploration_queue.md` items 11 and 12; `docs/nonlinearity_inventory.md` case 4;
`docs/records/2026-10/missing_physiology_review.md`;
`docs/records/2026-11/tardive_dyskinesia_construct_2026-11-07.md`;
`docs/records/2026-12/chronic_exposure_design_2026-12-05.md` as on `origin/main`;
`mechanistic_pathway_learning/graph/neurotransmission_regulation.py` (its docstring);
`configs/centrally_acting_drugs.csv`; the raw SIDER 4.1 file through the count script.

---

## 12. Bibliography entries proposed (not applied; `docs/references.bib` is unchanged)

In the convention of commit `8ad304c`: every field from the paper's PubMed record, confirmed against its Europe PMC
record (5 December 2026), with a note that says what is held. The entries below were generated from the saved
Europe PMC records, so author names are in the form those records give (initials for the older papers). 39
entries. None of these keys or DOIs is in `docs/references.bib` today. Not proposed: Banerjee et al. 1977 and
Glaubiger and Lefkowitz 1977 (no abstract, nothing quoted); Vinkers and Olivier 2012, already held (its DOI,
10.1155/2012/416864, is in the file). Every note opens with what is held, in capitals. If the owner takes these up,
building the entries into the file is a research step and goes through a Fable pass.

```bibtex
@article{ginovart2009d2,
  author  = {Ginovart, Nathalie and Wilson, Alan A. and Hussey, Doug and Houle, Sylvain and Kapur, Shitij},
  title   = {D2-receptor upregulation is dependent upon temporal course of D2-occupancy: a longitudinal [11C]-raclopride PET study in cats},
  journal = {Neuropsychopharmacology : official publication of the American College of Neuropsychopharmacology},
  year    = {2009},
  volume  = {34},
  number  = {3},
  pages   = {662--671},
  doi     = {10.1038/npp.2008.116},
  pmid    = {18688210},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). D2 number against occupancy in the cat by PET: +35% at one week and +20% at two weeks after continuous 80% occupancy, none at continuous 60% or transient 80%. The one study with the rise measured against its drive. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.1}
}

@article{muller1978dopaminergic,
  author  = {Muller, P. and Seeman, P.},
  title   = {Dopaminergic supersensitivity after neuroleptics: time-course and specificity},
  journal = {Psychopharmacology},
  year    = {1978},
  volume  = {60},
  number  = {1},
  pages   = {1--11},
  doi     = {10.1007/bf00429171},
  pmid    = {32574},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Review: supersensitivity after a single dose in animals against months to years for the clinical disorder. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.1}
}

@article{tadokoro2012chronic,
  author  = {Tadokoro, Shigenori and Okamura, Naoe and Sekine, Yoshimoto and Kanahara, Nobuhisa and Hashimoto, Kenji and Iyo, Masaomi},
  title   = {Chronic treatment with aripiprazole prevents development of dopamine supersensitivity and potentially supersensitivity psychosis},
  journal = {Schizophrenia bulletin},
  year    = {2012},
  volume  = {38},
  number  = {5},
  pages   = {1012--1020},
  doi     = {10.1093/schbul/sbr006},
  pmid    = {21402722},
  note    = {FULL TEXT HELD (full text read in the Europe PMC XML of PMC3446226, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess Y). D2 Bmax after 14 and 28 days of haloperidol or aripiprazole by minipump in the rat. Used for the ordering only: its sizes (2.5- to 3.4-fold) disagree with four other studies (1.2- to 1.4-fold), and it did not measure occupancy. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.1, 3.3}
}

@article{kornhuber1989spiperone,
  author  = {Kornhuber, J. and Riederer, P. and Reynolds, G. P. and Beckmann, H. and Jellinger, K. and Gabriel, E.},
  title   = {3H-spiperone binding sites in post-mortem brains from schizophrenic patients: relationship to neuroleptic drug treatment, abnormal movements, and positive symptoms},
  journal = {Journal of neural transmission},
  year    = {1989},
  volume  = {75},
  number  = {1},
  pages   = {1--10},
  doi     = {10.1007/bf01250639},
  pmid    = {2563750},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Human post-mortem putamen, 27 v 27: Bmax raised only with medication within three months of death; no difference between patients with and without movement disorders. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.1, 6.3}
}

@article{norman1987differential,
  author  = {Norman, A. B. and Battaglia, G. and Creese, I.},
  title   = {Differential recovery rates of rat D2 dopamine receptors as a function of aging and chronic reserpine treatment following irreversible modification: a key to receptor regulatory mechanisms},
  journal = {The Journal of neuroscience : the official journal of the Society for Neuroscience},
  year    = {1987},
  volume  = {7},
  number  = {5},
  pages   = {1484--1491},
  doi     = {10.1523/jneurosci.07-05-01484.1987},
  pmid    = {2952771},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Model form of D2 repopulation after EEDQ (constant production, loss proportional to amount); +21% under reserpine. ITS RATE CONSTANTS WERE NOT READ. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.1, 2.6}
}

@article{leff1984dopamine,
  author  = {Leff, S. E. and Gariano, R. and Creese, I.},
  title   = {Dopamine receptor turnover rates in rat striatum are age-dependent},
  journal = {Proceedings of the National Academy of Sciences of the United States of America},
  year    = {1984},
  volume  = {81},
  number  = {12},
  pages   = {3910--3914},
  doi     = {10.1073/pnas.81.12.3910},
  pmid    = {6587399},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Reserpine raises D2 number and speeds recovery after EEDQ. No rate in the abstract. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.6}
}

@article{neve1985denervation,
  author  = {Neve, K. A. and Loeschen, S. and Marshall, J. F.},
  title   = {Denervation accelerates the reappearance of neostriatal D-2 receptors after irreversible receptor blockade},
  journal = {Brain research},
  year    = {1985},
  volume  = {329},
  number  = {1-2},
  pages   = {225--231},
  doi     = {10.1016/0006-8993(85)90528-1},
  pmid    = {3156659},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). D2 turnover in rat striatum after EEDQ: loss constant 0.0052/h intact and 0.0054/h denervated, reappearance 2.8 v 3.8 fmol/mg protein/h. The source of the D2 half-life (5.6 d) and of the rise coming through production. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.6}
}

@article{zou1996chronic,
  author  = {Zou, L. L. and Cai, S. T. and Jin, G. Z.},
  title   = {Chronic treatment with (-)-stepholidine alters density and turnover of D1 and D2 receptors in striatum},
  journal = {Zhongguo yao li xue bao = Acta pharmacologica Sinica},
  year    = {1996},
  volume  = {17},
  number  = {6},
  pages   = {485--489},
  pmid    = {9863137},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). No DOI in PubMed or Europe PMC. Second laboratory for D2 turnover: k = 0.0049/h, half-time 141.4 h; after 21 days of (-)-stepholidine +43.7% with k = 0.0082 and r = 2.65. Also D1. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.6}
}

@article{dewar1997alterations,
  author  = {Dewar, K. M. and Paquet, M. and Reader, T. A.},
  title   = {Alterations in the turnover rate of dopamine D1 but not D2 receptors in the adult rat neostriatum after a neonatal dopamine denervation},
  journal = {Neurochemistry international},
  year    = {1997},
  volume  = {30},
  number  = {6},
  pages   = {613--621},
  doi     = {10.1016/s0197-0186(96)00069-1},
  pmid    = {9153003},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). D1 recovery half-life 53 h after EEDQ; one of three D1 values that disagree. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.6}
}

@article{fuxe1987evidence,
  author  = {Fuxe, K. and Agnati, L. F. and Merlo Pich, E. and Meller, E. and Goldstein, M.},
  title   = {Evidence for a fast receptor turnover of D1 dopamine receptors in various forebrain regions of the rat},
  journal = {Neuroscience letters},
  year    = {1987},
  volume  = {81},
  number  = {1-2},
  pages   = {183--187},
  doi     = {10.1016/0304-3940(87)90362-4},
  pmid    = {3320818},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). D1 turnover by autoradiography, k 0.0163 to 0.0315/h; disagrees with Zou 1996 and Dewar 1997. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.6}
}

@article{peroutka1980long,
  author  = {Peroutka, S. J. and Snyder, S. H.},
  title   = {Long-term antidepressant treatment decreases spiroperidol-labeled serotonin receptor binding},
  journal = {Science (New York, N.Y.)},
  year    = {1980},
  volume  = {210},
  number  = {4465},
  pages   = {88--90},
  doi     = {10.1126/science.6251550},
  pmid    = {6251550},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Long-term antidepressant treatment lowers serotonin ([3H]spiroperidol-labelled) and beta-adrenergic receptor numbers in rat frontal cortex; no size in the abstract. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.2}
}

@article{meyer2001paroxetine,
  author  = {Meyer, J. H. and Kapur, S. and Eisfeld, B. and Brown, G. M. and Houle, S. and DaSilva, J. and Wilson, A. A. and Rafi-Tari, S. and Mayberg, H. S. and Kennedy, S. H.},
  title   = {The effect of paroxetine on 5-HT(2A) receptors in depression: an [(18)F]setoperone PET imaging study},
  journal = {The American journal of psychiatry},
  year    = {2001},
  volume  = {158},
  number  = {1},
  pages   = {78--85},
  doi     = {10.1176/appi.ajp.158.1.78},
  pmid    = {11136637},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Human PET: 10% lower cortical 5-HT2A binding potential after 6 weeks of paroxetine at age 20 to 30, none at 30 to 40. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.2}
}

@article{yatham1999decrease,
  author  = {Yatham, L. N. and Liddle, P. F. and Dennie, J. and Shiah, I. S. and Adam, M. J. and Lane, C. J. and Lam, R. W. and Ruth, T. J.},
  title   = {Decrease in brain serotonin 2 receptor binding in patients with major depression following desipramine treatment: a positron emission tomography study with fluorine-18-labeled setoperone},
  journal = {Archives of general psychiatry},
  year    = {1999},
  volume  = {56},
  number  = {8},
  pages   = {705--711},
  doi     = {10.1001/archpsyc.56.8.705},
  pmid    = {10435604},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Human PET: lower cortical 5-HT2 binding after 3 to 4 weeks of desipramine; no size in the abstract. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.2}
}

@article{buckholtz1990lysergic,
  author  = {Buckholtz, N. S. and Zhou, D. F. and Freedman, D. X. and Potter, W. Z.},
  title   = {Lysergic acid diethylamide (LSD) administration selectively downregulates serotonin2 receptors in rat brain},
  journal = {Neuropsychopharmacology : official publication of the American College of Neuropsychopharmacology},
  year    = {1990},
  volume  = {3},
  number  = {2},
  pages   = {137--148},
  pmid    = {1969270},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). No DOI in PubMed or Europe PMC. 5-HT2 binding lower within 3 days of LSD in rat cortex, gone 96 h after; 5-HT1A, 5-HT1B, beta, alpha and D2 binding unchanged. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.2, 5.2}
}

@article{gray2001paradoxical,
  author  = {Gray, J. A. and Roth, B. L.},
  title   = {Paradoxical trafficking and regulation of 5-HT(2A) receptors by agonists and antagonists},
  journal = {Brain research bulletin},
  year    = {2001},
  volume  = {56},
  number  = {5},
  pages   = {441--451},
  doi     = {10.1016/s0361-9230(01)00623-2},
  pmid    = {11750789},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Review: 5-HT2A falls under antidepressants and antipsychotics alike; antagonist-induced internalisation. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.2, 3.3}
}

@article{battaglia1986vitro,
  author  = {Battaglia, G. and Norman, A. B. and Newton, P. L. and Creese, I.},
  title   = {In vitro and in vivo irreversible blockade of cortical S2 serotonin receptors by N-ethoxycarbonyl-2-ethoxy-1,2-dihydroquinoline: a technique for investigating S2 serotonin receptor recovery},
  journal = {Journal of neurochemistry},
  year    = {1986},
  volume  = {46},
  number  = {2},
  pages   = {589--593},
  doi     = {10.1111/j.1471-4159.1986.tb13008.x},
  pmid    = {2934516},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). 5-HT2 recovery after EEDQ in rat cortex: back to 74% at 7 days. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.2, 2.6}
}

@article{pinto1994comparative,
  author  = {Pinto, W. and Battaglia, G.},
  title   = {Comparative recovery kinetics of 5-hydroxytryptamine 1A, 1B, and 2A receptor subtypes in rat cortex after receptor inactivation: evidence for differences in receptor production and degradation},
  journal = {Molecular pharmacology},
  year    = {1994},
  volume  = {46},
  number  = {6},
  pages   = {1111--1119},
  doi     = {10.1016/s0026-895x(25)09858-x},
  pmid    = {7808431},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). The DOI is from Europe PMC; the PubMed record gave none. Recovery half-lives after EEDQ: 124.1 h (5-HT1A), 212.5 h (5-HT1B); 5-HT2A faster. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.6}
}

@article{wolfe1978presynaptic,
  author  = {Wolfe, B. B. and Harden, T. K. and Sporn, J. R. and Molinoff, P. B.},
  title   = {Presynaptic modulation of beta adrenergic receptors in rat cerebral cortex after treatment with antidepressants},
  journal = {The Journal of pharmacology and experimental therapeutics},
  year    = {1978},
  volume  = {207},
  number  = {2},
  pages   = {446--457},
  doi     = {10.1016/s0022-3565(25)31441-2},
  pmid    = {213556},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). The DOI is from Europe PMC; the PubMed record gave none. Desipramine lowers rat cortical beta-receptor density 35 to 40% within 5 to 7 days, back within 7; blocked by neonatal 6-hydroxydopamine; propranolol raises it. The source for the drive being the transmitter and not the compound. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.3, 3.3}
}

@article{bergstrom1979adrenergic,
  author  = {Bergstrom, D. A. and Kellar, K. J.},
  title   = {Adrenergic and serotonergic receptor binding in rat brain after chronic desmethylimipramine treatment},
  journal = {The Journal of pharmacology and experimental therapeutics},
  year    = {1979},
  volume  = {209},
  number  = {2},
  pages   = {256--261},
  doi     = {10.1016/s0022-3565(25)31650-2},
  pmid    = {220405},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). The DOI is from Europe PMC; the PubMed record gave none. Desipramine up to 12 weeks: cortical beta density down from week 1; alpha unchanged; "no consistent alteration" in cortical serotonin receptor density (disagrees in wording with Peroutka and Snyder 1980; ligand not named in the abstract). Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.2, 2.3}
}

@article{aarons1980elevation,
  author  = {Aarons, R. D. and Nies, A. S. and Gal, J. and Hegstrand, L. R. and Molinoff, P. B.},
  title   = {Elevation of beta-adrenergic receptor density in human lymphocytes after propranolol administration},
  journal = {The Journal of clinical investigation},
  year    = {1980},
  volume  = {65},
  number  = {5},
  pages   = {949--957},
  doi     = {10.1172/jci109781},
  pmid    = {6102572},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Human lymphocytes: beta-receptor density +43% by day 5 of propranolol; after stopping, the compound gone within 24 h, density raised for several days, orthostatic heart-rate response raised for 48 h. The cleanest measurement of a withdrawal state. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.3, 6.1}
}

@article{bristow1982decreased,
  author  = {Bristow, M. R. and Ginsburg, R. and Minobe, W. and Cubicciotti, R. S. and Sageman, W. S. and Lurie, K. and Billingham, M. E. and Harrison, D. C. and Stinson, E. B.},
  title   = {Decreased catecholamine sensitivity and beta-adrenergic-receptor density in failing human hearts},
  journal = {The New England journal of medicine},
  year    = {1982},
  volume  = {307},
  number  = {4},
  pages   = {205--211},
  doi     = {10.1056/nejm198207223070401},
  pmid    = {6283349},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Failing human left ventricle: beta-receptor density down 50 to 56%. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.3}
}

@article{miller1988tolerance,
  author  = {Miller, L. G. and Greenblatt, D. J. and Barnhill, J. G. and Shader, R. I.},
  title   = {Chronic benzodiazepine administration. I. Tolerance is associated with benzodiazepine receptor downregulation and decreased gamma-aminobutyric acidA receptor function},
  journal = {The Journal of pharmacology and experimental therapeutics},
  year    = {1988},
  volume  = {246},
  number  = {1},
  pages   = {170--176},
  doi     = {10.1016/s0022-3565(25)20998-3},
  pmid    = {2839660},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). The DOI is from Europe PMC; the PubMed record gave none. Mouse, lorazepam by pump: benzodiazepine-site binding down about 50% by day 7 with tolerance. Disagrees with Gallager 1984 and with the conclusion of Vinkers and Olivier 2012. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.4}
}

@article{miller1988discontinuation,
  author  = {Miller, L. G. and Greenblatt, D. J. and Roy, R. B. and Summer, W. R. and Shader, R. I.},
  title   = {Chronic benzodiazepine administration. II. Discontinuation syndrome is associated with upregulation of gamma-aminobutyric acidA receptor complex binding and function},
  journal = {The Journal of pharmacology and experimental therapeutics},
  year    = {1988},
  volume  = {246},
  number  = {1},
  pages   = {177--182},
  doi     = {10.1016/s0022-3565(25)20999-5},
  pmid    = {2455789},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). The DOI is from Europe PMC; the PubMed record gave none. After stopping lorazepam: binding at control by day 2, above control at day 4, control by day 7. One laboratory; an overshoot a single slow state cannot give. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.4, 6.1}
}

@article{gallager1984chronic,
  author  = {Gallager, D. W. and Lakoski, J. M. and Gonsalves, S. F. and Rauch, S. L.},
  title   = {Chronic benzodiazepine treatment decreases postsynaptic GABA sensitivity},
  journal = {Nature},
  year    = {1984},
  volume  = {308},
  number  = {5954},
  pages   = {74--77},
  doi     = {10.1038/308074a0},
  pmid    = {6322004},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Rat, diazepam 3 weeks or more: GABA subsensitivity reversed rapidly by Ro15-1788, with no change in benzodiazepine binding-site density or affinity. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.4}
}

@article{tempel1985neurochemical,
  author  = {Tempel, A. and Gardner, E. L. and Zukin, R. S.},
  title   = {Neurochemical and functional correlates of naltrexone-induced opiate receptor up-regulation},
  journal = {The Journal of pharmacology and experimental therapeutics},
  year    = {1985},
  volume  = {232},
  number  = {2},
  pages   = {439--444},
  doi     = {10.1016/s0022-3565(25)20595-x},
  pmid    = {2982011},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). The DOI is from Europe PMC; the PubMed record gave none. Rat, chronic naltrexone: brain opioid receptors 1.9-fold by day 8; mu and delta up, kappa and sigma not; back in 6 days. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.5, 6.1}
}

@article{yoburn1986pharmacodynamic,
  author  = {Yoburn, B. C. and Nunes, F. A. and Adler, B. and Pasternak, G. W. and Inturrisi, C. E.},
  title   = {Pharmacodynamic supersensitivity and opioid receptor upregulation in the mouse},
  journal = {The Journal of pharmacology and experimental therapeutics},
  year    = {1986},
  volume  = {239},
  number  = {1},
  pages   = {132--135},
  doi     = {10.1016/s0022-3565(25)23908-8},
  pmid    = {3020228},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). The DOI is from Europe PMC; the PubMed record gave none. Mouse, naltrexone pellet 8 days: binding +41% and +55%; morphine potency 2.5 times; nothing after 1 day. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.5, 6.1}
}

@article{williams2013regulation,
  author  = {Williams, John T. and Ingram, Susan L. and Henderson, Graeme and Chavkin, Charles and von Zastrow, Mark and Schulz, Stefan and Koch, Thomas and Evans, Christopher J. and Christie, Macdonald J.},
  title   = {Regulation of μ-opioid receptors: desensitization, phosphorylation, internalization, and tolerance},
  journal = {Pharmacological reviews},
  year    = {2013},
  volume  = {65},
  number  = {1},
  pages   = {223--254},
  doi     = {10.1124/pr.112.005942},
  pmid    = {23321159},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Review: the loss of mu-opioid receptor function under agonists is not explained. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.5}
}

@article{benmansour1999chronic,
  author  = {Benmansour, S. and Cecchi, M. and Morilak, D. A. and Gerhardt, G. A. and Javors, M. A. and Gould, G. G. and Frazer, A.},
  title   = {Effects of chronic antidepressant treatments on serotonin transporter function, density, and mRNA level},
  journal = {The Journal of neuroscience : the official journal of the Society for Neuroscience},
  year    = {1999},
  volume  = {19},
  number  = {23},
  pages   = {10494--10501},
  doi     = {10.1523/jneurosci.19-23-10494.1999},
  pmid    = {10575045},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Rat, 21 days of paroxetine or sertraline: SERT density in CA3 down 80 to 90%, mRNA unchanged; not with desipramine or phenelzine. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.5}
}

@article{pineyro1994desensitization,
  author  = {Piñeyro, G. and Blier, P. and Dennis, T. and de Montigny, C.},
  title   = {Desensitization of the neuronal 5-HT carrier following its long-term blockade},
  journal = {The Journal of neuroscience : the official journal of the Society for Neuroscience},
  year    = {1994},
  volume  = {14},
  number  = {5 Pt 2},
  pages   = {3036--3047},
  doi     = {10.1523/jneurosci.14-05-03036.1994},
  pmid    = {8182457},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Independent laboratory for the SERT loss: [3H]paroxetine Bmax down 70% and 60% after 21 days of paroxetine, Kd unchanged. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.5}
}

@article{benmansour2004regulation,
  author  = {Benmansour, Saloua and Altamirano, Alfonso V. and Jones, David J. and Sanchez, Teresa A. and Gould, Georgianna G. and Pardon, Marie Christine and Morilak, David A. and Frazer, Alan},
  title   = {Regulation of the norepinephrine transporter by chronic administration of antidepressants},
  journal = {Biological psychiatry},
  year    = {2004},
  volume  = {55},
  number  = {3},
  pages   = {313--316},
  doi     = {10.1016/s0006-3223(03)00676-0},
  pmid    = {14744474},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Desipramine lowers norepinephrine-transporter binding and uptake, paroxetine does not. The laboratory of Benmansour 1999, so one source with it. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.5}
}

@article{benwell1988evidence,
  author  = {Benwell, M. E. and Balfour, D. J. and Anderson, J. M.},
  title   = {Evidence that tobacco smoking increases the density of (-)-[3H]nicotine binding sites in human brain},
  journal = {Journal of neurochemistry},
  year    = {1988},
  volume  = {50},
  number  = {4},
  pages   = {1243--1247},
  doi     = {10.1111/j.1471-4159.1988.tb10600.x},
  pmid    = {3346676},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Human post mortem: smoking raises [3H]nicotine binding density; no size in the abstract. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.5}
}

@article{perry1999increased,
  author  = {Perry, D. C. and Dávila-García, M. I. and Stockmeier, C. A. and Kellar, K. J.},
  title   = {Increased nicotinic receptors in brains from smokers: membrane binding and autoradiography studies},
  journal = {The Journal of pharmacology and experimental therapeutics},
  year    = {1999},
  volume  = {289},
  number  = {3},
  pages   = {1545--1552},
  doi     = {10.1016/s0022-3565(24)38304-1},
  pmid    = {10336551},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). The DOI is from Europe PMC; the PubMed record gave none. Human post mortem: nicotinic binding 250 to 400% of control in cortex of smokers; second laboratory for Benwell 1988. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.5}
}

@article{shi1999chronic,
  author  = {Shi, D. and Daly, J. W.},
  title   = {Chronic effects of xanthines on levels of central receptors in mice},
  journal = {Cellular and molecular neurobiology},
  year    = {1999},
  volume  = {19},
  number  = {6},
  pages   = {719--732},
  doi     = {10.1023/a:1006901005925},
  pmid    = {10456233},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Mouse cortex, chronic caffeine: A1, nicotinic, muscarinic, serotonergic, GABA_A receptors and L-type channels raised; no sizes in the abstract. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.5}
}

@article{chou1985caffeine,
  author  = {Chou, D. T. and Khan, S. and Forde, J. and Hirsh, K. R.},
  title   = {Caffeine tolerance: behavioral, electrophysiological and neurochemical evidence},
  journal = {Life sciences},
  year    = {1985},
  volume  = {36},
  number  = {24},
  pages   = {2347--2358},
  doi     = {10.1016/0024-3205(85)90325-x},
  pmid    = {2989634},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Rat, caffeine 2 weeks: more [3H]-CHA binding sites, affinity unchanged; no size. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.5}
}

@article{green1986chronic,
  author  = {Green, R. M. and Stiles, G. L.},
  title   = {Chronic caffeine ingestion sensitizes the A1 adenosine receptor-adenylate cyclase system in rat cerebral cortex},
  journal = {The Journal of clinical investigation},
  year    = {1986},
  volume  = {77},
  number  = {1},
  pages   = {222--227},
  doi     = {10.1172/jci112280},
  pmid    = {3003150},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Rat cortex, caffeine 28 days: A1 receptors shifted to the high-affinity state; beta-receptors 233 to 190 fmol/mg. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.5, 3.3}
}

@article{holtzman1991role,
  author  = {Holtzman, S. G. and Mante, S. and Minneman, K. P.},
  title   = {Role of adenosine receptors in caffeine tolerance},
  journal = {The Journal of pharmacology and experimental therapeutics},
  year    = {1991},
  volume  = {256},
  number  = {1},
  pages   = {62--68},
  doi     = {10.1016/s0022-3565(25)23061-0},
  pmid    = {1846425},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). The DOI is from Europe PMC; the PubMed record gave none. Rat cortex, caffeine to complete tolerance: no change in number or affinity of adenosine sites; disagrees with Chou 1985 and Shi and Daly 1999. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 2.5}
}

@article{hansen2022mapping,
  author  = {Hansen, Justine Y. and Shafiei, Golia and Markello, Ross D. and Smart, Kelly and Cox, Sylvia M. L. and Nørgaard, Martin and Beliveau, Vincent and Wu, Yanjun and Gallezot, Jean-Dominique and Aumont, Étienne and Servaes, Stijn and Scala, Stephanie G. and DuBois, Jonathan M. and Wainstein, Gabriel and Bezgin, Gleb and Funck, Thomas and Schmitz, Taylor W. and Spreng, R. Nathan and Galovic, Marian and Koepp, Matthias J. and Duncan, John S. and Coles, Jonathan P. and Fryer, Tim D. and Aigbirhio, Franklin I. and McGinnity, Colm J. and Hammers, Alexander and Soucy, Jean-Paul and Baillet, Sylvain and Guimond, Synthia and Hietala, Jarmo and Bedard, Marc-André and Leyton, Marco and Kobayashi, Eliane and Rosa-Neto, Pedro and Ganz, Melanie and Knudsen, Gitte M. and Palomero-Gallagher, Nicola and Shine, James M. and Carson, Richard E. and Tuominen, Lauri and Dagher, Alain and Misic, Bratislav},
  title   = {Mapping neurotransmitter systems to the structural and functional organization of the human neocortex},
  journal = {Nature neuroscience},
  year    = {2022},
  volume  = {25},
  number  = {11},
  pages   = {1569--1581},
  doi     = {10.1038/s41593-022-01186-3},
  pmid    = {36303070},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess Y). PET atlas of the resting density of 19 receptors and transporters in more than 1,200 people; a baseline, not plasticity; the 19 are not named in the abstract. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 5.1}
}

@article{hamilton1990desensitization,
  author  = {Hamilton, C. A. and Yakubu, M. A. and Howie, C. A. and Jardine, E. and Reid, J. L.},
  title   = {Desensitization and down-regulation of brain alpha 2-adrenoceptors by centrally acting antihypertensive drugs},
  journal = {British journal of clinical pharmacology},
  year    = {1990},
  volume  = {30 Suppl 1},
  pages   = {131S--134S},
  doi     = {10.1111/j.1365-2125.1990.tb05484.x},
  pmid    = {2176517},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Rabbit, clonidine 6 days: [3H]yohimbine binding lower in hindbrain. A JOURNAL SUPPLEMENT WHOSE REVIEW STATUS IS NOT DETERMINED: never cited alone (the rule of 2 December 2026). Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 5.2}
}

@article{cerrito1985rat,
  author  = {Cerrito, F. and Preziosi, P.},
  title   = {Rat brain alpha 2-pre- and postsynaptic receptors are different or differently modulated?},
  journal = {Journal of neuroscience research},
  year    = {1985},
  volume  = {14},
  number  = {4},
  pages   = {423--431},
  doi     = {10.1002/jnr.490140405},
  pmid    = {2867226},
  note    = {ABSTRACT ONLY (abstract read through the PubMed connector, 5 December 2026; fields from the PubMed record, confirmed against the Europe PMC record the same day; Europe PMC isOpenAccess N). Rat, yohimbine or mianserin 12 days: alpha-2 autoreceptor function raised in hypothalamus, [3H]p-aminoclonidine binding unchanged. Cited in docs/records/2026-12/receptor_plasticity_design_2026-12-05.md, section 5.2}
}
```
