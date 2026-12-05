<!-- A record: corrected by a dated addition, not by an edit. -->

# Receptor-number plasticity: the design pass of exploration item 12 (decision 9.118)

Research pass of 5 December 2026, on Fable (`claude-fable-5-2`) throughout; no fallback occurred. Read against the
worktree's `main` at `665c34b0`. **This record rules nothing and changes no code, rule or registered document.** The
design is the owner's (row 9.118 of `docs/open_decisions.md`); what follows is what is measured, three candidate
designs with what each needs and costs, and a recommendation. Its progress log is
`receptor_plasticity_design_2026-12-05.progress.md` beside it, and the pages it read are saved in
`data/raw/public_pages/receptor_plasticity_2026-12-05/` of the main checkout (not committed), each with its address,
time and SHA-256.

**Wording.** "Compound", "medication" or "treatment" is used in place of the word the 5 December 2026 wording rule
avoids. The word is kept only inside quotations, titles, file names, identifiers and field names.

**What was and was not measured.** No built graph and no `data/processed` directory exists on this container, so
**nothing here is measured on any graph**; section 8 says what a graph measurement would decide. One count was taken,
not on a graph: the SIDER 4.1 terms that name a time course, split by the receptor class a compound enters at
(section 6.2). The sums in sections 2.7 and 4 are arithmetic on published numbers and are marked as this pass's own.

**Its companion.** The item 11 pass finished the same day
(`docs/records/2026-12/chronic_exposure_design_2026-12-05.md`, in worktree `agent-a0f343b033db06262`, not yet on
`main` when this was written). It recommends *plateau readings*: each compound read on up to three families of steady
states, *acute* (the slow adaptive relations held at rest), *adapted* (the registered readout) and *lowered* (the slow
states held at their adapted values while the exposure is stepped back down). Those readings need an adaptive process
to read, and it leaves that process to this pass. This record builds on it and does not repeat its sections on time,
on the reading-point costs or on the accounts of tardive dyskinesia; section 10 lists where the two disagree.

---

## 0. The answer in brief

1. **Receptor number does change under sustained exposure, by tens of per cent, within days to about two weeks, and
   it reverses on the same scale.** Striatal D2 binding rises 20 to 40 per cent under sustained antagonism in rat, cat
   and man (one rat study reports far more); cortical beta-adrenoceptors fall 35 to 40 per cent under desipramine
   within 5 to 7 days and return within 7; brain mu and delta opioid receptors rise 1.9-fold by day 8 of naltrexone
   and return in 6 days; cortical 5-HT2A binding falls about 10 per cent in young patients after 6 weeks of
   paroxetine. Section 2 gives each with species, method and region.
2. **The sign is not always the homeostatic one, so no default sign is safe.** D2, beta-adrenoceptors and mu/delta
   opioid receptors move against the change in their signalling. Three of the cases read do not: 5-HT2A falls under
   antagonists as well as agonists; nicotinic binding rises under the agonist nicotine; and the serotonin transporter
   is lost under its own inhibitors. The benzodiazepine site is disputed between two laboratories.
3. **What drives the change is the receptor's signalling, not the compound's occupancy.** Aripiprazole, a partial
   agonist, occupied D2 receptors and raised their number not at all where haloperidol did; desipramine lowered
   beta-adrenoceptors it does not bind, and not after the noradrenergic terminals were removed. So the adaptive state
   has to be driven by the propagated field at the receptor, which rules out an adaptation term at entry as the
   general form.
4. **Number times occupancy is a product.** A receptor population that is 80 per cent blocked and 35 per cent larger
   signals at 0.27 of rest, not at 0.55: more receptors that are nearly all blocked rescue little. The graph's own
   receptor nodes take the product as a sum to first order (the docstring of
   `mechanistic_pathway_learning/graph/neurotransmission_regulation.py`), which is five times too generous at that
   occupancy under the fractional reading of the state. This decides between the designs.
5. **Recommendation (section 9): a receptor-amount node whose adaptive input is a curated edge from the receptor's
   own activity, and whose effect on the receptor is a gain applied in a second pass, not an added edge.** It is
   design 2's object read by design 1's device. It gives the three plateau families of the item 11 record with one
   further linear solve each, keeps each pass linear in the field, holds the product exactly, and works for a
   receptor a compound reaches only through propagation and for a gene perturbation. Edges are entered only where a
   measurement gives the sign, with two sources a row; a receptor with no measurement gets no adaptive edge, which is
   what the model does today.
6. **The limits to say out loud.** (i) Number is not the whole adaptation: chronic diazepam lowered GABA sensitivity
   with no change in binding-site number, and D2 receptors shift affinity state as well as number. (ii) Receptor
   number is the wrong first test for tardive dyskinesia: it rises within weeks where the disorder takes months, and
   in the one human post-mortem series read, binding did not differ between patients with and without movement
   disorders. The design is better tested on withdrawal-emergent effects, where the measurements are direct.
   (iii) Both the drive and the response are measured together for one receptor only (D2, in the cat), so every other
   gain would be learned inside a bound or shared. (iv) An amount node is, in the adapted reading of a linear field,
   proportional to its receptor across every compound, so it gives the head nothing new there; what is new comes from
   the acute and lowered readings and from the product.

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
its Europe PMC record; one full text (Tadokoro et al. 2012). Every source is a journal article; none is a preprint.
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
(v) A partial agonist at the same receptor does not raise it.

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
homeostatic edge at `HTR2A` would give the wrong sign for 16 of the 110 admitted compounds of
`configs/centrally_acting_drugs.csv` that list it, most of them antagonists there.

### 2.3 Beta-adrenoceptors

| finding | species, region | method | exposure | source |
| --- | --- | --- | --- | --- |
| "a 35 to 40% decrease in the density of beta adrenergic receptors"; isoproterenol-stimulated cAMP down 35 to 45 per cent, EC50 unchanged; "maximal decreases being observed within 5 to 7 days"; "Within 7 days after cessation ... returned to normal"; blocked by neonatal 6-hydroxydopamine; propranolol "led to increases in maximal ISO-stimulated cAMP accumulations and beta adrenergic receptor density" | rat, cerebral cortex | [125I]iodohydroxybenzylpindolol binding; cAMP in slices | desipramine 7 to 21 days; pargyline; iprindole; propranolol | Wolfe et al. 1978 |
| Cortical density decreased "After 1 week" and "throughout a 12-week administration period"; subcortical only "after 6 weeks"; hippocampus lowered, striatum not; alpha binding unchanged | rat | [3H]dihydroalprenolol binding | desipramine 6 mg/kg/d | Bergstrom and Kellar 1979 |
| "By day 5 of propranolol administration the density of beta-adrenergic receptors had increased 43 +/- 4%"; after abrupt withdrawal the compound left plasma "within 24 h" and density "did not return to pretreatment level for several days"; orthostatic rise in heart rate increased "during the first 48 h after propranolol withdrawal" | human, lymphocyte membranes | [125I]iodohydroxybenzylpindolol binding | propranolol 160 mg/d, 8 days | Aarons et al. 1980 |
| "a 50 to 56 per cent reduction in beta-receptor density, a 45 per cent reduction in maximal isoproterenol-mediated adenylate cyclase stimulation" | human, failing left ventricle, 11 against 6 | [3H]dihydroalprenolol binding | heart failure, not a compound | Bristow et al. 1982 |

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
| Benzodiazepine-site binding decreased "primarily between days 4 and 7, with an approximately 50% decrement in each region by day 7"; "Apparent affinity in vivo ... was unchanged"; tolerance on the rotarod over the same days; muscimol-stimulated chloride uptake decreased at day 7 | mouse; cortex, hypothalamus, hippocampus | specific uptake of [3H]Ro15-1788 in vivo; membranes; synaptoneurosomes | lorazepam by osmotic pump, 14 days | Miller et