# Fixed quantities, the membrane-potential row, held nodes, shared pools, class routing and slopes (pass SETTLE-FIXED, 12 December 2026)

Prepared for the owner of perturbation-symptom-modules. Queue item 12 of the Fable queue. This record proposes and
does not rule. Nothing but this record, its progress log
(`settle_fixed_quantities_and_pools_2026-12-12.progress.md`) and the pass folder of saved pages was written; no code,
config, decision row, registration text or study-sheet content was changed, and nothing was committed.

**Model.** Fable 5.2 (`claude-fable-5-2`), named in the system prompt and checked at the first step; no fallback at
any step.

**What it answers.** Six of the 28 questions that section 4 ("Needs a Fable pass") of the as-decided settle-point
analysis of 8 December 2026 (`settle_point_as_decided_2026-12-08.md`, on Opus) left to research, in the order the
queue gave them: Q3 (quantities fixed before the loop, departure A1), Q11 (the membrane potential, A8 and B1), Q9
(held nodes, A6), Q8 (shared pools, A5), Q7 (class routing and the bottleneck, A4 and choice O5) and Q20 (slopes,
choice O3). Each section gives what physiology says, as concretely as the graph needs; what that does to the
departure it cites (confirmed, removed, narrowed or sized); and options for the owner.

**Three kinds of statement, kept apart.** *Measured*: a number or sentence read in a source, cited with its
identifier and the copy read. *Inferred*: arithmetic or reasoning done here from measured values, written out.
*Not settled*: what no source read here decides. A statement about the graph says which graph: **no v5 graph exists**
(`data/processed` is empty on this machine), so the graph is read from the code of this worktree and, for counts, from
**graph H**, the scratch hybrid build of 8 December 2026 that pass DEPL also used
(`<scratchpad>/nax_edge_challenge_1208/chk_H`, head `4c764622`, 36,896 nodes, 261,059 stored edges, option (c) for
Nax, no gene and protein split; not a release, and not the v5 graph). Counts from H were taken on 12 December 2026 and
are to be re-taken on v5.

**Sources.** Nearly every source was read as its abstract in Europe PMC's record (through
`experiments/read_public_page.py`, one request a second, each saved in the pass folder with address, time and
SHA-256); where a full text was read it says so. An abstract-only reading is named as such beside the claim. Section 8
lists every work relied on with PMID, DOI or PMCID and the copy read, for the licence verification and the
`docs/references.bib` entries, which are Opus work and not done here.

**Wording.** "Compound", "medication" and "treatment" are used throughout, as CLAUDE.md asks; where a repository
file or identifier carries the other word it is named as it is.

## 0. The answers in brief

(Written last, by the continuation of 12 December 2026. Each answer is a summary of its section and adds nothing to
it; the options are in each section's last subsection, and nothing here is a ruling.)

| Question | What physiology says, in one line | The departure it cites | Section |
| --- | --- | --- | --- |
| Q3, quantities fixed before the loop | Each of the four fixed quantities depends on a state the loop moves, by measured amounts: resting tone holds 9% to 19% of striatal D2 receptors and perturbations move tone by factors of up to 3.5; a state-dependent binder's occupancy about doubles per 5 mV; openable shares move 1.5% to 11% per mV; one study compound (topiramate) lowered neuronal cytosolic pH by about 0.2 in one slice preparation, a class effect of carbonic anhydrase inhibition is shown only at millimolar concentrations, and for lysosomes under lipophilic amines only the direction was read | A1 (N5): narrowed for occupancy (close to exact where the occupancy is measured in vivo and the agonist does not move), confirmed and sized for state-dependent binding and openable shares, confirmed in direction for pH (sized for one compound) | 1 |
| Q11, the membrane potential | A carrier's stoichiometric current is worth tenths of a millivolt on the one bound available; the uncoupled conductance of some carriers is the part that is not small; cross-ion terms are about a tenth of a pore's response; classes differ in their resting constants by an amount no source read here sizes (the one range read, -61 to -94 mV, is among neurons of one type in one of two states); binding is single-site at pore blockers and not at ligand-gated channels, voltage gates or receptors with reserve | A8: sized and narrowed. B1: exact at `VM_c`; the single-site premise fails for three edge classes | 2 |
| Q9, held nodes | The cell's energy, oxygen and redox sensors read currency pools through regulator edges that the graph holds and the rule cuts (585 on scratch graph H); the degree rule also holds three non-cofactors on H, tryptophan among them; the outside pools' steady-state sensitivity is zero for K+ by measurement, for Na+ by argument and unsourced for Cl- | A6: confirmed, split in three (substrate edges; regulator edges; nodes that are not cofactors) | 3 |
| Q8, shared pools | A pool has a release share and a clearance share per class, held by different classes, and neither is near equal: astrocytes carry 0.8 to 0.9 of forebrain glutamate uptake and one neuron class all of a monoamine's release, against 1/19 each in the model; the shares differ by region | A5: confirmed and sized larger than the analysis's example (a carrier halved at a 0.9 share: +82% exact, +2.6% by the equal mean) | 4 |
| Q7, class routing and the bottleneck | Opposite responses to one transmitter in two populations are measured: two pairs sit inside one model class (striatum; layer 5 projection classes), one lies between two classes (serotonin at cortical interneurons against pyramidal neurons; one case, abstracts, not searched further); a step's expression is neither a multiplier on the response nor one thing: a conjunction is a minimum, a chain enzyme a capacity with excess (hyperbolic), a receptor's number scales the slope and keeps the ceiling, a channel's or carrier's number is a share at its target. Series steps do not multiply | A4: confirmed for the mechanism; the sign part is live between classes for at least one sourced case (the two within-class cases are A12's), the size part is live. O5: N(b x), not b N(x) | 5 |
| Q20, slopes | There is no single range: single-site steps lie in (0, 1], cooperative ones reach their Hill coefficient (sourced to 3.4), an endocrine feedback edge 4 to 7, a pool against a saturable drain has no upper limit; no per-edge slope is sourced for regulatory edges; system slopes run from 0 to above 1 (a three-kinase cascade end to end: 4 to 5) and do not bound the edges | O3: a bound below one is confirmed not to be the physiology; where 9.167 sources an edge's constant the slope is already supplied and the gain can stay fixed at 1 | 6 |

**Three findings that cut across the questions.**

1. *Expression, shares and pools are one matter in form, and three matters in what can be computed.* Sections 2, 4
   and 5 arrive at the same algebra from three sides: a class's expression belongs on the share an edge carries at
   its target in that class (a conductance share at `VM_c`, a turnover share at a pool, a route's share at a
   convergence node). One positive number per node and class, and an equal mean over 19 copies, are both stand-ins
   for it. The three shares need three different inputs, and only the first of them can be formed from the present
   class weights (corrected 12 December 2026 after the check of substance, finding B4; this item first said all
   three were "computed from expression and class abundance"): (a) a pool's turnover share compares one reaction's
   gene rule across classes, which the present weights do, and lacks class abundance (section 4); (b) a route's
   share at a convergence node compares different genes within one class, and a class weight is each gene's
   expression relative to that gene's own top class, a per-gene scale, so it needs expression on one scale across
   genes, and a transduction weight besides, since RNA share is neither protein share nor functional share (5.2);
   (c) a conductance share at `VM_c` needs conductances, which differ between channel genes by unitary conductance
   and open probability whatever their expression. None of the three adds a learned parameter; (b) and (c) are not
   computable from the expression table as the model now holds it.
2. *Most remedies read a state the loop already holds and add no parameter*: occupancy from the settled agonist,
   openable share and state-dependent occupancy from the settled `VM_c`, ion state from the settled proton node,
   regulator edges out of currency pools, the cross-ion matrix, sourced slopes with gains at 1. Each is an amendment
   of a registered form, and several are among 9.168's typed operators.
3. *What nothing read here supplies*, and a further pass would have to source: per-class abundance or membrane area;
   per-class resting constants; current densities of the carriers; control coefficients of the graph's reactions; a
   typical slope for regulatory edges in neurons; the settled rise of an agonist under its own antagonist in people.

## 1. Q3. Quantities fixed before the loop (departure A1, instance N5)

**The question.** "Endogenous tone at the study's targets and how far perturbations move it; state-dependent binding at
therapeutic exposure; which compartments' pH the perturbations move; whether openable shares move over the settled
membrane-potential range."

**What is fixed, read from the registration.** Four quantities are computed once and held while the loop settles:
the occupancy that scales a compound's input ("occupancy can be a per-[compound] input weight computed before the
loop", `docs/study_sheet.md`, case 5; item 29's "occupancy = C / (C + Kd)"); the state dependence of a binding ("a
stated limit of a steady-state response", item 37i); a compound's ion state ("taken at the compartment's sourced in
vivo pH", item 37j); and the share of a voltage-gated population that can open, read at -72.6 mV (item 37e). In the
decided model the agonist's level, the membrane potential `VM_c` and each compartment's proton node are states of the
loop (37f (6) puts the pH ceiling inside it), so each fixed quantity depends on something the loop moves.

The arithmetic below is `settle_fixed_quantities_and_pools_2026-12-12_checks.py` (output beside it), blocks F1 to F4;
each line there marks its inputs SOURCED or TEST.

### 1.1 Endogenous tone at the targets, and how far perturbations move it

**Measured.**

- *Tone exists at rest and is not small at every target.* In people, acute dopamine depletion raised the
  availability of striatal D2 receptors by 9% +/- 7% in 18 controls and by 19% +/- 11% in 18 untreated patients with
  schizophrenia (Abi-Dargham et al. 2000, abstract). So about a tenth to a fifth of striatal D2 receptors are held by
  endogenous dopamine at rest, and the share differs between the reference population and a treated population (which
  bears on C6 of the analysis, not asked here). A second source for the method and its limits: Laruelle 2000 (review,
  abstract) finds the evidence that changing synaptic dopamine changes radiotracer binding "unequivocal", and also
  that the changes "might not be fully accounted by a simple occupancy model", naming agonist-induced receptor
  internalisation. So the 9% and 19% are occupancies under the occupancy model, with that caveat.
- *A perturbation moves the tone at its own target, and by different amounts in different regions.* Haloperidol and
  sulpiride, D2 antagonists, "enhanced the outflow of dopamine in the striatum and nucleus accumbens" of the rat, while
  in medial prefrontal cortex sulpiride did not and haloperidol's effect was attenuated; clozapine raised dopamine in
  all three (Moghaddam and Bunney 1990, abstract; the sizes are not in the abstract). The mechanism the authors and
  the field give, block of the release-inhibiting autoreceptor, is a loop the graph would hold as an edge from the D2
  receptor to dopamine release.
- *A perturbation moves the tone at other targets by large factors, and the size depends on duration.* A
  meta-analysis of 42 microdialysis studies (798 rats) of serotonin reuptake inhibitors found that extracellular
  serotonin in frontal cortex drops within the first week and then rises, "up to 350% of prior treatment baseline"
  over the next two weeks, while hippocampus, prefrontal cortex, nucleus accumbens and ventral tegmental area rise
  within three days (Fritze et al. 2017, abstract). So the tone at every serotonin receptor moves by a factor of up to
  3.5 under a single study medication, with a sign that changes over the first weeks in one region (that sign change
  over time is C5's and 9.118's matter). Microdialysis values are compared here within one transmitter, before and
  after, which the uniform-method rule's microdialysis exception allows; they are not compared across transmitters.
- *Removing a transporter moves tone less than its clearance share predicts, because the cell adapts.* In mice with
  no dopamine transporter the lifetime of extracellular dopamine is 300 times longer, yet extracellular dopamine is
  "only 5 times greater", with content down 95% and release down 75% (Jones et al. 1998, abstract). This is a germline
  perturbation of the kind the study labels, and its settled tone is set by a product (release times lifetime) in
  which both factors moved, in opposite directions: A1's case, measured.

**Inferred (block F1).** For one site shared by an agonist at l = L/K_L and a competitive antagonist at b = C/K_B:

1. *Resting tone alone makes little difference, if the occupancy used is one measured in vivo.* The exact fractional
   change of the agonist's occupancy is -b/(1 + l + b), which is exactly minus the antagonist's occupancy in the
   presence of the agonist. An occupancy measured by PET in a living brain is that quantity. An occupancy computed as
   C/(C + Kd) is b/(1 + b), the value with no agonist: at a baseline dopamine occupancy of 0.09 and an in vivo
   antagonist occupancy of 0.70 it is 0.719, and at a baseline of 0.19 it is 0.742. So the error of ignoring resting
   tone is 3% to 6% of the input at D2 at these values. (The analysis's test case, -0.900 against -0.818, took
   l = 1, an agonist holding half the receptors at rest; the D2 measurement gives l of 0.10 to 0.23.)
2. *Moved tone makes a large difference, and can reverse the additive node's sign.* If the antagonist's block raises
   the agonist (the autoreceptor loop), the exact change of the agonist's occupancy at an antagonist occupancy of 0.70
   and a baseline of 0.09 is -0.556 for a 50% rise in tone, -0.416 for a doubling and -0.016 for the 3.5-fold rise the
   serotonin meta-analysis reports for a different transmitter. The decided node adds the antagonist's input to the
   agonist edge's message: -0.245, +0.210 and +1.575, the last two of the wrong sign. With a Michaelis-Menten map on
   the agonist's edge (9.167 (1)) it gives -0.265, +0.135 and +1.157: the edge map does not repair it. The product of
   the two edge factors, (1 - occupancy)(1 + f) - 1, gives -0.569, -0.450 and -0.143, within 0.04 of exact for rises
   up to a doubling (0.013 and 0.034). The rises of 50% and 100% are test values: no source read here gives the size of the settled
   rise of dopamine under a D2 antagonist in people.

**What it implies for A1 (N5, occupancy before the loop).** *Narrowed, then confirmed in the narrowed part.* Fixing
the occupancy before the loop is close to exact where (i) the occupancy is one measured in vivo and (ii) the agonist's
level does not move. It departs where the perturbation moves the agonist at the same site: an antagonist at a
receptor that also restrains its own agonist's release (D2, and by the same structure the other release-inhibiting
autoreceptors), an antagonist given with a medication that raises its agonist, and any positive or negative modulator,
whose effect is a product with the tone by definition (`docs/study_sheet.md`, case 2). The remedy the analysis listed
as an addition, a product of edge factors or a shared denominator at the receptor node, is one of 9.168's candidate
operators ("an occupancy shared at one site"), and F1 shows the product of the two factors is within a few percent of
the shared-denominator law at D2's low resting occupancy.

**Graph terms.** Node kinds: a receptor protein node (for example `PROTEIN:DRD2`) with two in-edges of different
kinds, the compound's entry edge (`targets`, weight the occupancy) and the agonist's `binds` edge from the
extracellular transmitter metabolite node; the loop closes through the release reaction of that transmitter. The
departure sits at receptor nodes with both in-edges where a path leads from the receptor back to its agonist's pool.

**Not settled.** The settled rise of an agonist under its own antagonist in people; resting occupancy by the
endogenous agonist at targets other than striatal D2 (not searched here: each is a source of its own, and the
repository's PET rows of item 29 are the place to add them); whether item 29's occupancies for the study's medications
are in vivo measurements or computed from C and Kd, row by row (a reading of `configs`, engineering).

### 1.2 State-dependent binding at therapeutic exposure

**Measured.** For three sodium-channel anticonvulsants in rat hippocampal neurons: phenytoin binds inactivated
channels with "an estimated Kd of approximately 7 microM" and resting channels weakly, binds slowly ("approximately
10(4) M-1 sec-1"), and "Prolonged depolarizations of at least several seconds were necessary for significant block by
therapeutic concentrations" (Kuo and Bean 1994, abstract). Lamotrigine: "an apparent dissociation constant of
approximately 7 microM for LTG binding to the inactivated channels (K(I)), and a dissociation constant more than 200
times larger for LTG binding to the resting channels", with the block at each holding potential described "by
one-to-one binding curves" (Kuo and Lu 1997, abstract). Carbamazepine: "apparent dissociation constant approximately
25 microM" for inactivated channels, with a binding rate about five times phenytoin's (Kuo et al. 1997, abstract).
These are two independent sets of experiments from one laboratory; a second laboratory was not read.

**Inferred (block F2).** With slow binding at equilibrium, the apparent constant is
K_app = 1/((1 - h)/K_R + h/K_I), h being the inactivated share the membrane potential sets. Taking K_I = 7 uM and
K_R = 1,400 uM (lamotrigine's lower bound) and a free concentration of 8 uM (a test value; the repository's exposure
rows hold each medication's own), the occupancy is 0.088 at h = 0.08, 0.182 at h = 0.19, 0.293 at h = 0.36 and 0.395
at h = 0.57. The shares 0.08 and 0.19 are what the repository's sourced curves give Nav1.1 and Nav1.6 at -72.6 mV, and
0.36 and 0.57 what they give 5 and 10 mV more depolarised for Nav1.6 (1.3). So for this class the occupancy is nearly
proportional to the inactivated share: a settled depolarisation of 5 mV about doubles it. A single occupancy computed
with one Kd cannot be right for both an isoform at 8% and one at 19% inactivated, and 37i's one gate per medication
shared over Nav1.1, Nav1.2 and Nav1.6 carries one occupancy to all three.

Two further points the sources make. The binding is slow (seconds), so in a firing neuron the occupancy follows the
time-averaged inactivated share, spikes and sustained depolarisations included, not the share at the settled
subthreshold potential; that part is A9's (only the subthreshold steady state is claimed) and is not closed by
recomputing occupancy from `VM_c`. And "one-to-one binding curves" answers part of Q11 (2.4): this binding step is
single-site.

**What it implies.** *Confirmed and sized* for the sodium-channel class: the fixed occupancy can be wrong by a
factor of about two per 5 mV of settled potential, and differs about twofold between isoforms at rest. *Not
examined* for other state-dependent binders (open-channel blockers of NMDA receptors, use-dependent calcium-channel
blockers): each needs its own two constants.

**Graph terms.** A compound's `targets` edge onto `PROTEIN:SCN1A`, `PROTEIN:SCN2A`, `PROTEIN:SCN8A` (item 37i's gate),
whose weight would be C/(C + K_app) with K_app a function of that isoform's inactivated share, itself a function of
`VM_c`. No new parameter: K_I and K_R are sourced per medication and the inactivation curve per isoform is already
held for 37e.

### 1.3 Whether openable shares move over the settled membrane-potential range

**Measured (already in the repository).** The item 37e pass and its check of 28 November 2026
(`docs/records/2026-11/item37e_pass_check_2026-11-28.md`, rows 14 to 25) hold steady-state inactivation curves read
from sources: Nav1.1, Nav1.2, Nav1.3 and Nav1.6 with midpoints of -59.4, -60.5, -58.6 and -64.3 mV and slopes of 5.5,
4.9, 5.9 and 5.7 mV (Qiao et al. 2014, Table 1), giving available shares of 0.917, 0.922, 0.915 and 0.811 at -72.6 mV;
T-type shares at -72.6 mV of 0.428, 0.381 and 0.613 for Cav3.1, Cav3.2 and Cav3.3 (Chemin et al. 2002) and 0.47 for
native human Cav3.2; native sodium channels at 0.894 in basket cells and 0.712 in CA1 pyramidal cells (abstract only).
Read here: a selective T-type blocker showed "a window component of Ca2+ channels in neurons and its contribution to
the resting membrane potential of thalamic neurons", and bursts can be evoked "at depolarized potentials where the vast
majority of T-type channels are inactivated" (Dreyfus et al. 2010, abstract; PMC sent no full text, so the size in mV
was not read; row 9.113 holds a derived "about 3.3 mV").

**Inferred (block F3).** From those curves, the available share against the settled potential:

| Population | -77.6 mV | -72.6 mV (registered) | -70.6 mV | -67.6 mV | -62.6 mV |
| --- | --- | --- | --- | --- | --- |
| Nav1.1 | 0.965 (+5%) | 0.917 | 0.885 (-4%) | 0.816 (-11%) | 0.641 (-30%) |
| Nav1.2 | 0.970 (+5%) | 0.922 | 0.887 (-4%) | 0.810 (-12%) | 0.606 (-34%) |
| Nav1.6 | 0.912 (+12%) | 0.811 | 0.751 (-7%) | 0.641 (-21%) | 0.426 (-48%) |
| Cav3.1, slope 5 to 7 mV (assumed; the source's slope is not held) | 0.605 to 0.670 | 0.428 | 0.360 to 0.334 | 0.268 to 0.216 | 0.152 to 0.092 |

The local sensitivity is d ln(a)/dV = -(1 - a)/k: 1.5% per mV for Nav1.1, 3.3% per mV for Nav1.6 and 8% to 11% per mV
for Cav3.1. So the answer is yes, and unevenly: sodium channels whose midpoint lies 12 mV or more above rest barely
move for a shift of 2 mV and lose a tenth to a fifth for 5 mV; T-type channels, whose midpoint lies below rest, lose
about half their openable share for a 5 mV depolarisation and gain about half for a 5 mV hyperpolarisation.

**How far the settled potential moves** is not settled by any source read here, and cannot be read from a graph: no
v5 graph exists, and 37f owes "the two-sided bound on `VM_c` in state units ... computed from the built edges once
item 37 is built". The one measured spread read here is within a single cell type and is not a resting potential
of the kind -72.6 mV stands for: in striatal spiny neurons recorded intracellularly in vivo the Down state, the more
polarised of two preferred levels, "varied among neurons from -61 to -94 mV" (Wilson and Kawaguchi 1996, abstract).
It shows that neurons of one type sit tens of millivolts apart in that state; it is not a between-class figure, and
no between-class figure for resting potential was read (see 2.3). (Corrected 12 December 2026 after the check of
substance, finding B5: this sentence first called the range "the spread between classes at rest".)

**What it implies.** *Confirmed and sized.* The ceiling 37e cuts at -72.6 mV is right to within 5% for sodium
channels if `VM_c` settles within 2 mV of rest and wrong by 10% to 50% beyond 5 mV; for T-type channels it is wrong by
about 20% at 2 mV. The same curves that give the share at -72.6 mV give it at any potential, so the remedy needs no new
sourcing.

### 1.4 Which compartments' pH the perturbations move

**Measured.**

- *Cytosol, neurons.* Carbonic anhydrase inhibitors lower neuronal intracellular pH: sulthiame (1.0 to 1.5 mM) and
  acetazolamide (0.5 to 1.0 mM) "reversibly decreased pHi by 0.18 +/- 0.05 (SD) and 0.17 +/- 0.10 (SD) pH units,
  respectively, within 10 min" in CA3 neurons, while the poorly permeant benzolamide did not (Leniger et al. 2002,
  abstract). Topiramate at 25 to 50 uM "lowered the steady-state pHi of BCECF-AM-loaded neuronal somata by
  0.18+/-0.07 pH units in CO(2)/HCO(3)(-)-buffered solution", "without affecting membrane potential or input
  resistance", through "a combined effect on Na(+)-independent Cl(-)/HCO(3)(-) exchange and CA" (Leniger et al. 2004,
  abstract). Three compounds, two papers, one laboratory, one preparation (hippocampal slices; the topiramate
  paper names the 4-aminopyridine slice model). **Reach, corrected 12 December 2026 after the check of substance,
  finding B3.** The sulthiame and acetazolamide figures were taken at millimolar bath concentrations. The check
  takes those as far above what patients' plasma reaches and topiramate's 25 to 50 uM as near its therapeutic range;
  that comparison is not sourced in this record for any of the three and is owed from the repository's exposure rows
  or a label. Neither sulthiame nor acetazolamide is named in any file of `configs/` in this worktree (grep, 12
  December 2026); topiramate and zonisamide are. So the measured fall that bears on a study compound is
  topiramate's alone: one paper, one laboratory, somata of CA3 neurons in one slice model. Zonisamide, the other
  study compound that inhibits carbonic anhydrase, was not read.
- *Extracellular fluid and plasma.* Topiramate "can cause metabolic acidosis in some patients", by impairing renal
  bicarbonate reabsorption and proton excretion through carbonic anhydrase inhibition (Mirza et al. 2009, review,
  abstract). The size in brain interstitial fluid was not read.
- *Lysosomes.* Resting lysosomal pH "seems to be 4.7-4.8", and "Exposure of the cells to various weak bases ... causes
  the pH to increase" (Ohkuma and Poole 1978, abstract; macrophages). Lipophilic amines with pKa above 6
  "can accumulate in lysosomes", which "contributes to the large volume of distribution characteristic of numerous
  cardiovascular and central nervous system [medications]" (the bracket replaces one word); agents that collapse the
  lysosomal pH gradient cut the cellular partitioning of propranolol and imipramine "by at least 40%" (Kazmi et al.
  2013, abstract; hepatocyte line). So the distribution of the many study medications that are lipophilic amines
  depends on lysosomal pH, and weak bases can raise it (macrophages; the abstract gives neither the concentrations
  nor the size); whether and how far therapeutic exposure raises it in neurons was not read.
- *In general.* Brain pH is regulated by Na+/H+ exchange, Na+-driven and passive Cl-/HCO3- exchange and Na+-HCO3-
  cotransport, with differences "among the functionally and morphologically diverse neurons and glial cells", and
  electrical activity itself shifts intracellular and extracellular pH (Chesler 2003, review, abstract).

**Inferred (block F4).** A fall of 0.18 in cytosolic pH (the size measured for topiramate; for any other compound a
test value) lowers the neutral fraction of a base of pKa 8.0 or 9.5 by
31% to 34% (a base's neutral fraction is nearly proportional to 10^(pH - pKa) when pKa is well above pH), and the
lysosome-to-cytosol ratio of a monobasic amine from about 243 to 169 (pKa 8.0); a rise of 0.5 in lysosomal pH lowers
that ratio from 243 to 77 (the 0.5 is a test value: no size of a lysosomal rise was read). So where the
compartment's pH moves, a compound's ion state and its trapped share, which
37j fixes at resting pH, move by tens of percent, and for a lysosomotropic amine the compound moves the very pH its
own distribution is computed from.

**What it implies.** *Confirmed in direction for three compartments; sized for one compound in one preparation.*
(Restated 12 December 2026 after the check of substance, finding B3; the first wording gave "about -0.18" to the
carbonic anhydrase inhibitors among the study's medications as a group.) What was measured: one study compound,
topiramate, lowered the cytosolic pH of CA3 neuronal somata by 0.18 at 25 to 50 uM in one slice model (one paper,
one laboratory). A class effect of carbonic anhydrase inhibition on neuronal pH is shown only at millimolar
concentrations of two compounds that are not in the study's files. The extracellular compartment has a direction
(systemic acidosis in some patients) and no size in brain interstitial fluid. The lysosome has a direction (up,
under weak bases, in macrophages) and no size at therapeutic exposure, in neurons or elsewhere. So 37j's fixed pH is
a departure in direction for carbonic anhydrase inhibitors and for lysosomotropic amines; its size at therapeutic
exposure is sourced for topiramate's cytosolic effect alone. For compounds outside those two groups nothing read
here moves a compartment's pH, so 37j's resting-pH reading stands for them. Owed: zonisamide; brain pH under
acetazolamide or topiramate in people (magnetic resonance spectroscopy); lysosomal pH under therapeutic
concentrations of a lipophilic amine in neurons; the exposure comparison above. In graph terms: the proton node of
the cytosol (`MAM02039c`), of the extracellular space (`MAM02039e`) and of
the lysosome (`MAM02039l`), the compartments item 22a lists; the compound's ion-state class and its `sequesters`
weight are the fixed quantities that would read them.

### 1.5 Options for the owner (Q3)

Each is an option, not a ruling. None adds a learned parameter; each reads a state the loop already holds.

- **O-3a. Occupancy at a receptor with tone.** (i) Keep the fixed occupancy and state the limit: right where the
  agonist does not move. (ii) Take 9.168's shared-denominator or product operator at receptor nodes that have both a
  compound's entry edge and an endogenous agonist's `binds` edge, so that the agonist's settled level divides the
  block; F1 gives the size at D2. (ii) is the closer to physiology; it is an amendment of 37f (1) and item 42 (1), as
  9.168 already says.
- **O-3b. Which occupancy enters.** Where a PET occupancy measured in vivo exists, use it as the input (it already
  includes resting tone); where the occupancy is computed from C and Kd, either divide by (1 + l) with l sourced
  (striatal D2: 0.10 from 9% baseline occupancy) or state the 3% to 6% excess. Under the uniform-method rule the
  choice should be one method across the medications compared, with the other recorded beside the row.
- **O-3c. State-dependent binders.** (i) Keep "a stated limit" (37i). (ii) Compute the occupancy per isoform from
  K_I, K_R and that isoform's inactivated share at -72.6 mV (fixed before the loop, but no longer one number for three
  isoforms). (iii) As (ii) with the share read from the settled `VM_c` at each solve. (ii) needs only sourced
  constants and removes the twofold isoform error; (iii) also follows the settled potential.
- **O-3d. Openable share.** (i) Keep the share at -72.6 mV. (ii) Evaluate each population's sourced inactivation
  curve at the settled `VM_c`, so the ceiling moves with the state. (ii) is closer; it makes the ceiling a function of
  a state, which 37f (3)'s "sourced upward headroom per node" does not say, so it would be an amendment. A middle
  course: build (i), measure on v5 how far `VM_c` settles from rest under the study's perturbations, and rule then;
  F3's table says a range within 2 mV makes (i) adequate for sodium channels and not for T-type channels.
- **O-3e. Ion state and pH.** (i) Keep the resting-pH reading for every compound. (ii) For the carbonic anhydrase
  inhibitors and for lysosomotropic amines only, read the ion state and the trapped share from the settled proton
  node of the compartment. (ii) is closer in direction for those two groups and changes nothing for the rest; the
  size it would correct is sourced for one compound (topiramate, cytosol, one slice preparation) and unsourced for
  the lysosome, so what (ii) gains at therapeutic exposure is not known from anything read here.

## 2. Q11. The membrane potential (departures A8 and B1)

**The question.** "The size of electrogenic-carrier currents the perturbations move; the cross-ion response matrix;
per-class constants; whether channel and other binding edges are single-site, so that an edge Michaelis-Menten map is
the physiology."

**What the row is, read from the registration and the code.** Decision 9.112, ruled 4 and 7 November 2026, builds
`VM_c`'s row from conductance edges out of the conductive pores (weight g_i |E_i - V_rest| / g_total) and six pool
edges, the three cytosolic ones weighted by the pump-clamped sensitivities S_Na 0.0995, S_K 0.0035 and S_Cl 0.833 and
the three extracellular ones at 0. The row states what is left out: the electrogenic carriers' current ("a pool route
that (3) clamps to near zero, turning a wrong sign into an absent one"), "the pump's own current", "the cross-ion
chloride shift", volume, and one generic neuron's constants for every class
(`mechanistic_pathway_learning/graph/membrane_potential.py`, whose comment calls the registered sensitivities "the
DIAGONAL of a 3x3 response matrix whose cross-terms are not zero"). No v5 graph carries this build yet; what follows
is read from the code's constants and from the records the repository holds, and says so.

### 2.1 The size of electrogenic-carrier currents

**Already in the repository (derived there from one source model, Düsterwald et al. 2018, re-solved on Fable on 4
November 2026 and recorded in row 9.112).** Any sustained ion current, through a pore or a carrier, moves the settled
potential by +7.0 (Na+) or +10.7 (K+) mV per uA/cm2 of inward positive charge, against 1/g_total = 9.1.

**Inferred here (block F5), from the same constants.** That response decomposes, per uA/cm2 of sustained inward Na+
current, into the current itself (+9.09 mV), the ion's own pool (-0.48), the other two pools (+0.85, of which chloride
+0.66) and the pump's change of current (-2.44): sum +7.02, which reproduces the row's +7.0. For K+: +9.09, -0.06,
+1.09 (chloride +0.97) and +0.61: sum +10.73, reproducing +10.7. So **a carrier under the ruled row keeps only its
own-pool term, which is -7% of the true response for a Na+-coupled carrier and -1% for a K+-coupled one**: the row's
"absent" is accurate, and the missing part is the current term almost entirely. What decides whether that matters is
the size of the carrier's current, in uA/cm2 of the membrane whose potential `VM_c` stands for.

**Measured.**

- *Stoichiometry (charge per cycle).* The neuronal glutamate transporter EAAT3 moves "three sodium ions and one
  proton ... with each glutamate ion into the cell, while one potassium ion is transported out" (Zerangue and
  Kavanaugh 1996, abstract); a second source gives the same for EAAT1 to 3 and says the GABA transporters "are
  coupled to two sodium ions" (Zhou and Danbolt 2013, full text). Inference: two net positive charges enter per
  glutamate.
- *Whose membrane carries it.* EAAT2 is "about 95% of the total glutamate uptake activity in young adult forebrain
  tissue" and "predominantly expressed in astrocytes", with "about 10%" in hippocampal nerve terminals; EAAT3, the
  neuronal carrier, is present at a tissue content "about 100 times lower than that of EAAT2"; GAT3 is astrocytic and
  GAT1 "mostly neuronal", in GABAergic terminals (Zhou and Danbolt 2013, full text). So most of the glutamate
  carriers' current is on astrocytes, which `VM_c`, a neuronal potential, does not stand for.
- *How large glutamate uptake is against the resting leak.* An energy budget for rodent grey matter puts "the
  resting potential" at 13% of signalling energy "and glutamate recycling using only 3%" (Attwell and Laughlin 2001,
  abstract; a budget built from anatomical and physiological data, so a model's output, not a direct measurement).
- *Carriers also conduct.* Substrates of the dopamine transporter "elicit inward currents that are Na(+)-dependent
  and blocked by cocaine. These currents are primarily comprised of anions and result in an excitatory response in DA
  neurons at lower DA concentrations than are required for D2 autoreceptor activation" (Ingram et al. 2002,
  abstract; cultured rat neurons). EAAT4 and EAAT5 "have the largest chloride conductance, and may function more as
  inhibitory glutamate receptors than as transporters" (Zhou and Danbolt 2013, full text). So for some carriers the
  electrical effect is an uncoupled, substrate-gated anion conductance, which is a pore's behaviour and has no place
  in either the pool route or the stoichiometric current.
- *The pump.* The module's own constants give a resting Na+ leak current of 2.70 uA/cm2 and a pump current of
  0.90 uA/cm2, worth -8.2 mV, which is the difference between the source's -72.6 mV and the -64.4 mV of its passive
  conductances (`membrane_potential.py`, `passive_resting_potential_millivolts`).

**Inferred (block F5).**

1. *An upper bound for glutamate uptake on the generic neuron.* If the whole of the budget's glutamate-recycling
   share were Na+ entry on the neuron, it would be 3/13 of the resting Na+ current, 0.62 uA/cm2, worth 4.4 mV; at the
   10% of EAAT2 found in terminals it is 0.06 uA/cm2, 0.4 mV. Both overstate it: recycling energy includes glutamine
   synthesis and vesicle loading, and the terminal's membrane is not the soma's. So a complete block of neuronal
   glutamate uptake moves `VM_c` by tenths of a millivolt through its stoichiometric current, on this bound.
2. *A partial loss of the pump is not a loss of the pump's current.* With the source's pump law (rate proportional to
   the cube of [Na+]i/[Na+]o), a neuron with half its pumps reaches the same Na+ efflux at a cytosolic Na+ 26% higher;
   the pump current at the new steady state is again a third of the Na+ influx. So the pump's "own current" moves with
   Na+ influx (the -2.44 mV term above, which every Na+ pore and carrier needs), not with pump expression; a pump
   perturbation reaches `VM_c` through the pools (about -1.1 mV through E_Na at half the pumps, first order), which
   the ruled pool edges carry.

**What it implies for A8.** *Sized, and narrowed.* (i) The stoichiometric current of the transmitter carriers on
neurons is small on the bound above (tenths of a millivolt for glutamate; not sourced for the monoamine and GABA
carriers, whose flux densities were not read). (ii) The part of the carrier gap that is not small by that argument
is the uncoupled conductance of DAT (and, by its sources, EAAT4 and EAAT5), which changes excitability and is a
conductance edge that the pore classification (GO:0005216 plus a single-ion rule, 9.112 (d)) leaves out by design
because it excludes carriers. (iii) The pump-current term matters for every Na+ route into the cell (pores included:
it is 35% of the Na+ answer), not for pump perturbations.

**Not settled.** The current densities of GAT1, DAT, SERT and NET on the neurons that carry them (terminal
membranes); the size of DAT's anion conductance against a dopamine neuron's resting conductance (the abstract gives
none); whether the astrocyte's membrane potential should be a node (astrocytes are a cell class of the model, and
they carry most of the carrier current).

### 2.2 The cross-ion response matrix

**Already in the repository** (`docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md`, section 1;
reproduced by `experiments/derive_pump_leak_pool_sensitivity.py`), d ln[ion]_i per uA/cm2 of sustained inward flux,
extracellular concentrations constant:

| inward flux of | d ln[Na+]i | d ln[K+]i | d ln[Cl-]i |
| --- | --- | --- | --- |
| Na+ | +0.0995 | -0.0109 | +0.1366 |
| K+ | -0.0248 | +0.0035 | +0.1990 |
| Cl- | +0.0126 | +0.0014 | +0.8330 |

It comes from one model (Düsterwald et al. 2018). A second, independent source for the structure, not the numbers:
Kay 2017 (abstract) shows that in a pump-leak cell "The movement of water and ions is constrained by both osmotic and
charge balance", which is what couples one ion's current to the others' pools; its numbers were not read.

**Inferred (block F5).** In two of the three rows the largest entry is off the diagonal: a Na+ or a K+ current moves
chloride more than its own pool. At `VM_c` the chloride shift is worth +0.66 mV per uA/cm2 of Na+ current and +0.97
per uA/cm2 of K+ current, against own-pool terms of -0.48 and -0.06. As a share of the whole response it is 9% for
both. So the cross-ion terms are larger than the diagonal terms the build registers and smaller than the current
term by a factor of ten.

**What it implies.** *Sized: second order beside the current term.* For a pore, which has its conductance edge, the
dropped cross-ion terms are about a tenth of its response. For a carrier, which has no current edge, they are larger
than what the row keeps but small beside what it lacks. The matrix is fixed numbers from the same source as the
diagonal, so carrying it needs no parameter: it needs edges from each cytosolic pool's driving reactions to the other
two pools, or the three pools solved together.

### 2.3 Per-class constants

**Measured.**

- Striatal spiny neurons in vivo sit at two preferred potentials, a Down state that "varied among neurons from -61 to
  -94 mV" and an Up state "from -71 to -40 mV", set by potassium conductances (Wilson and Kawaguchi 1996, abstract).
  Both ranges are among neurons of this one cell type (one model class, `medium_spiny_neuron`), recorded with
  intracellular electrodes in vivo; neither is a between-class figure, and the Down state is one of two states, not
  a resting potential under the convention of the generic neuron's -72.6 mV.
- Across the literature, neuron types "cluster by biophysical properties into six to nine superclasses" in a
  dataset normalised for recording conditions over many electrophysiological properties together; the same abstract
  says experimental conditions "can explain a substantial degree of the literature-reported biophysical variability
  observed within a neuron type" (Tripathy et al. 2015, abstract). So a raw spread of reported potentials is partly
  method and not physiology, and the abstract gives no resting potential, for a type or a superclass.
- Thalamic neurons have a T-type window current that contributes to their resting potential (Dreyfus et al. 2010,
  abstract); the repository holds its conductance as about 1.7 uS/cm2, "which would weigh about 3.3 mV, more than the
  whole chloride term, against the 0.012 mV this build gives every cell class" (`membrane_potential.py`, decision
  9.113).
- The chloride reversal potential is set by the balance of chloride loaders and extruders, which differs by cell
  class and age: KCC2's induction turns GABA_A responses "from depolarizing to hyperpolarizing", and reducing KCC2
  "produces a marked positive shift in the reversal potential of GABAA responses" (Rivera et al. 1999, abstract).

**Inferred.** The generic neuron's -72.6 mV and its conductance shares (K+ 0.636, Na+ and Cl- 0.182 each) are one
point, and classes differ from it: that much rests on the thalamic window current and on KCC2 and E_Cl above. How
far they differ is not sourced. The only range read, -61 to -94 mV, is within one cell type, in one of its two
states (corrected 12 December 2026 after the check of substance, finding B5; this sentence first read "a range that
spans at least -61 to -94 mV between and within classes"). The -85 mV below is a test value. Three consequences for
the graph, in kind: the
weight of every conductance edge, g_i |E_i - V_rest| / g_total, changes with the class's V_rest and g_total (a K+
pore's driving force is 22.5 mV at -72.6 mV and about 10 mV at -85 mV); the openable shares of 1.3 change with it
(a T-type population is about half available at -72.6 mV and, on 1.3's curves, mostly available at -85 mV); and the
sign of a chloride conductance edge, sign(E_Cl - V_rest), can differ between classes.

**What it implies.** *Confirmed that classes differ; the size is not sourced.* (Corrected 12 December 2026, finding
B5: this paragraph first put the size at "of the order of the row's own terms", on the within-type range, and read
the superclass result as "six to nine sets of constants would cover the measured diversity".) Per-class constants
are not sourced as a table by anything read here. The superclass result is a clustering on normalised data over many
properties; it does not say that six to nine sets of resting constants would cover the classes, and the same
abstract warns that recording conditions explain much of the reported variability within a type. One sized case is
in the repository: the thalamic T-type window current, about 3.3 mV (derived, decision 9.113).

**Not settled.** A per-class table of V_rest, input conductance and E_Cl for the model's classes (a sourcing pass of
its own, under the uniform-method rule: one preparation and one junction-potential convention across classes, as 37e
did for the gating curves; the per-type resting potentials of the database Tripathy et al. describe, NeuroElectro,
under one recording convention, are the candidate source and were not tried by either pass or by the correction of 12
December 2026); what to do with classes that fire spontaneously and have no resting potential (A9's
question; not sourced here).

### 2.4 Whether channel and other binding edges are single-site

Two steps are easily run together and should be kept apart: binding (a ligand's concentration to the fraction of
proteins bound or open) and, at `VM_c`, the conductance law (the fraction of a conductance removed to the change in
potential).

**The conductance law does not depend on the binding's form.** The analysis's B1 result, that a Michaelis-Menten
edge map with e = 1 - (the pore's conductance share) reproduces a single pore's block exactly, is a property of
V = sum(g E)/sum(g) with the blocked fraction as its input. It holds whatever relates concentration to blocked
fraction. *Confirmed as derived; no physiology to add.*

**Binding: measured.**

- *Pore blockers: single-site where read.* Lamotrigine's block at each holding potential "could be described by
  one-to-one binding curves" (Kuo and Lu 1997, abstract). One medication, one source; phenytoin and carbamazepine are
  described with single dissociation constants by the same laboratory.
- *Agonists at ligand-gated channels: mostly not single-site.* The repository's own sourced Hill coefficients
  (`docs/records/2026-11/item37e_pass_check_2026-11-28.md`, rows 1 to 8 and 26 to 29): 5-HT3A 3.0; glycine receptor
  alpha1-beta 3.4 and native 1.7; P2X2 2.3; GABA-A alpha1-beta2-gamma2S 1.6; NMDA glycine site 1.37 (GluN2A) and 1.18
  (GluN2B); nicotinic alpha4-beta2 1.2; and delta-containing GABA-A receptors at 0.5 to 1.1, with two sources
  disagreeing. Item 37e already rules that "A ligand-gated population's Hill coefficient is sourced and not assumed to
  be 1".
- *Voltage gating: far from single-site.* At least 12 gating charges move to open a sodium channel (Hirschberg et al.
  1995, abstract), which at the limiting slope is an e-fold change in open probability per about 2 mV (inference:
  RT/F = 26.7 mV divided by 12). The `voltage_gates` edges out of `VM_c` are Boltzmann functions, not
  Michaelis-Menten ones, as 37e's curves already treat them.
- *Receptors with reserve: single-site binding, but a response that is not the binding curve.* At striatal dopamine
  autoreceptors "maximal and half-maximal responses were calculated to require occupancy of 30 and 3.8% of the total
  receptor pool" (Meller et al. 1987, abstract; rat, in vivo). So an edge from an agonist to that receptor's response
  half-saturates at a concentration about 25 times below the agonist's binding constant (inference: occupancy 3.8% is
  L/K = 0.04), and the same abstract shows partial agonists there have efficacies of 0.05 to 0.19 of a full agonist.
- *Transport.* The glutamate carriers bind three sodium ions per cycle (2.1), so their rate is not first order in
  sodium; the Hill coefficient for sodium was not read.

**What it implies for B1 and for 9.167's plan.** *B1's exactness at `VM_c` stands. The premise "single-site, so an
edge Michaelis-Menten map is the physiology" holds for pore blockers and fails for three edge classes*: agonist to
ligand-gated channel (Hill 1.2 to 3.4, sourced, and below 1 for delta-containing GABA-A receptors), `VM_c` to
voltage-gated reaction (Boltzmann), and agonist to a receptor with reserve (Michaelis-Menten in form, but with a
functional half-saturation constant well below the binding constant). The last bears on 9.167's plan, which sources
an edge's K as "Km, Ka or Ki": for a receptor with reserve a binding Ki would put the edge's slope at rest,
e = K/(K + S0), too high.

### 2.5 Options for the owner (Q11)

- **O-11a. Carriers at `VM_c`.** (i) Keep the stated limit (carriers absent). (ii) Add a current edge for each
  electrogenic carrier on a neuronal membrane, weighted by its sourced resting current density times the row's
  per-current response (+7.0 mV per uA/cm2 for Na+-coupled charge): no learned parameter, but a current density per
  carrier, which nothing read here supplies beyond a bound for glutamate. (iii) Add conductance edges only for
  carriers with a sourced uncoupled conductance (DAT on dopamine neurons; EAAT4 and EAAT5), treating that mode as the
  pore it is. On the sizes found, (iii) addresses the part that is not small; (ii) is the complete version and waits
  on sourcing. Under the analogy rule, (iii) is built only for a carrier a source names: DAT, EAAT4 and EAAT5 here,
  not SERT or NET by family resemblance.
- **O-11b. Cross-ion terms and the pump current.** (i) Keep the diagonal (stated limit; about a tenth of a pore's
  response). (ii) Register the full 3x3 matrix and the pump coefficient (-24.5 mV per unit fractional change in
  cytosolic Na+), all fixed numbers already derived in the repository from the one source. (ii) is closer and adds no
  parameter; it rests on one model, and a second pump-leak model would be the second source.
- **O-11c. Per-class constants.** (i) Keep one generic neuron, with the thalamic exception stated. (ii) Source
  V_rest, g_total and E_Cl per class or per group of classes, under one recording convention, and assign the model's
  classes to them; how many sets are needed is not known from anything read here (the "six to nine" of Tripathy et
  al. is a clustering over many normalised properties, not a count of sets of resting constants; corrected 12
  December 2026, finding B5), and whether such a table can be sourced at all is itself to be found out. (iii)
  Let the per-pore conductances be learned inside sourced bounds where 9.170's criterion admits them, which the owner
  already named as that rule's first case. (ii) and (iii) are compatible: (ii), if it can be sourced, supplies the
  bounds (iii) needs.
- **O-11d. The edge map's form by edge class.** Pore blockers: Michaelis-Menten in the blocked fraction (exact at
  `VM_c`). Agonist to ligand-gated channel: Hill with the sourced coefficient, as 37e rules. `VM_c` to a
  voltage-gated reaction: the sourced Boltzmann curve. Agonist to a receptor with reserve: Michaelis-Menten with a
  functional constant (EC50) where one is sourced, the binding constant recorded beside it and the difference
  recorded as method-dependent. This is a proposal for the list 9.81 (3) and 9.167 send to Fable, not a ruling.

## 3. Q9. Held nodes (departure A6)

**The question.** "Which sensors read currency pools, and the outside ion pools' true steady-state sensitivity."

**What is held, read from the registration and the code.** "a currency node's outgoing edges are dropped" (item 22a
of `docs/preregistration.md`); the linear-response encoder's currency metabolites "receive the response but do not
pass it on". Which nodes are currency is set by `mechanistic_pathway_learning/graph/tag_currency_metabolites.py`: a
name list (the nucleotides and their mono- and diphosphates, NAD(H), NADP(H), FAD, FMN, CoA, acetyl-CoA, water,
protons, O2, CO2, bicarbonate, H2O2, phosphate, ammonia, Na+, K+, Cl-, Ca2+, Mg2+, iron, zinc, sulfate, H2S, SAM, SAH,
THF, glutathione), plus any metabolite whose degree is at or above the 0.995 quantile, minus the transmitters of
`NEVER_CURRENCY_NAMES` and the neuronal ion pools (`NEURON_` identifiers). The proton nodes are read after the loop as
the pH weight (item 22a; inside the loop under 37f (6)). The three extracellular ion pools take weight 0 into `VM_c`
(9.112, ruled 7 November 2026).

### 3.1 Which sensors read currency pools

**Measured on graph H (the scratch hybrid build of 8 December 2026; not a release, not v5; counts taken 12 December
2026).** 271 nodes are currency. Their outgoing edges, all dropped by the rule: 11,017 `substrate_of`, 1,688
`cofactor_of`, 432 `inhibits`, 131 `activates` and 22 `binds`. The last three kinds are regulator edges, in which the
currency metabolite is read as a signal and not consumed as a substrate: they reach 242, 102 and 14 distinct gene
nodes; `cofactor_of` reaches 1,049; 1,147 distinct gene nodes in all (H has no gene and protein split). Most are BRENDA activator and
inhibitor rows. Among them are the cell's known sensors of these pools, each present on H as an edge and each cut:

| Currency node on H | Dropped edge | Target | What the source read here says |
| --- | --- | --- | --- |
| AMP, cytosol `MAM01334c` | `activates` | `PRKAA1`, `PRKAA2`, `PRKAB1`, `PRKAB2`, `PRKAG1`, `PRKAG3` (AMPK) | AMPK "is a crucial cellular energy sensor ... activated by falling energy status", and "regulates ... neuronal membrane excitability" (Hardie et al. 2012, abstract); "AMP can cause > 10-fold allosteric activation even at concentrations 1-2 orders of magnitude lower than ATP" (Gowans et al. 2013, abstract) |
| ATP, cytosol `MAM01371c` | `inhibits` | `RCT_1296024`, "Activation of ATP sensitive Potassium channels in n[...]" | "In responding to cytoplasmic nucleotide levels, ATP-sensitive potassium (K(ATP)) channel activity provides a unique link between cellular energetics and electrical excitability" (Nichols 2006, abstract) |
| O2, cytosol `MAM02630c` | `activates` | `EGLN2`, `EGLN3` (HIF prolyl hydroxylases) | "The Km values for O2 were slightly above its atmospheric concentration, indicating that the HIF-P4Hs are effective oxygen sensors" (Hirsilä et al. 2003, abstract) |
| NAD+, cytosol `MAM02552c` | `cofactor_of` | `SIRT1`, `SIRT2`, `SIRT3`, `SIRT4` | NAD+ "can rewire metabolism, activate sirtuins" and "links energy status with adaptive cellular and organismal responses" (Cantó et al. 2015, review, abstract) |
| ATP, ADP, UTP, UDP, AMP, extracellular (`MAM01371e`, `MAM01285e` and others) | `binds` (22 edges, OmniPath) | `P2RX1`, `P2RX3`, `P2RX4`, `P2RX7`, `P2RY1`, `P2RY2`, `P2RY4`, `P2RY6`, `P2RY11` to `P2RY14`, `GPR17`, `TRPM4` | not read here: purinergic transmission is the standard reading of these receptors, and no source was read for it in this pass |
| ATP, extracellular `MAM01371e` | `substrate_of` | `MAR08474`, "ATP diphosphohydrolase (phosphate-forming)" | the ectonucleotidase step from released ATP towards adenosine; not read here |
| Ca2+, cytosol, the Human-GEM copy `MAM01413c` | 207 `cofactor_of`, 45 `inhibits`, 11 `activates` | among them `PDE1A`, `PDE1C`, `PTK2B`, `CAPN1`, `SRR` (serine racemase) | not read here. The neuronal pool `NEURON_MAM01413c` is not currency and passes on to 13 reactions (the transmitter releases, anoctamins, ryanodine receptors), so calcium-dependent release is kept and calcium-dependent enzymes are cut |

Sensors named by the sources read here that have **no edge on H at all**, so that lifting the currency rule would not
restore them: bicarbonate onto soluble adenylyl cyclase ("bicarbonate directly stimulates mammalian soluble adenylyl
cyclase (sAC) activity in vivo and in vitro in a pH-independent manner", Chen et al. 2000, abstract; on H bicarbonate's
four regulator edges go to `CA3`, `ALAD`, `GATM` and `LNPEP`, and `ADCY10` receives only Ca2+ and Mg2+ as cofactors);
SAM onto SAMTOR ("binding directly to SAMTOR with a dissociation constant of approximately 7 uM"; "methionine
starvation reduces SAM levels below this dissociation constant", Gu et al. 2017, abstract; not searched for on H by
gene, so its absence is not asserted); extracellular Ca2+ onto the calcium-sensing receptor (`CASR` receives `binds`
edges from tryptophan and spermine only).

**Found while counting, and not asked: three held nodes that are not cofactors.** On H the degree rule tags the
cytosolic copies of **tryptophan** (`MAM03089c`, degree 149), **arginine** (`MAM01365c`, 162) and **L-carnitine**
(`MAM02348c`, 250). So tryptophan's `substrate_of` edges into tryptophan hydroxylase (`MAR02119` and `MAR04537`, gene
rule `ENSG00000129167 or ENSG00000139287`, TPH1 or TPH2) and arginine's into nitric oxide synthase (`MAR02023`,
`MAR04190`, `RCT_418436`, `RCT_202127`) are dropped, while cytosolic tyrosine (`MAM03101c`, degree 140), just under
the cut, passes on to tyrosine hydroxylase. Physiology runs the other way for tryptophan: brain serotonin
rises with rises of plasma and brain tryptophan that "never exceeded the concentrationis that occur nocturnally in
untreated aninmals" (the spelling is the abstract's), so "physiological changes in plasma tryptophan concentration
influenice brain serotonin levels" (Fernstrom and Wurtman 1971, abstract; rat), and in people acute tryptophan
depletion gives "a substantial lowering of synthesis" of serotonin measured by PET (Nishizawa et al. 1997, abstract).
The tag depends on the degree distribution of the graph it was computed on, so whether v5 tags these three is to be
checked on v5; on H it holds the precursor whose supply physiology says limits serotonin synthesis.

**Inferred: which of these pools move, and so which cuts matter.** A held node is harmless if the pool it stands
for does not move under the study's perturbations. The sources say which signal each sensor reads: AMPK reads AMP at
concentrations one to two orders below ATP (Gowans), so the pool that carries the energy signal is AMP (and ADP), not
ATP; the hydroxylases' Km for O2 lies above any tissue concentration, so their rate follows O2 nearly in proportion
over the whole physiological range (inference from a Km above the working range); SAMTOR's constant lies inside the
range SAM moves through under methionine restriction (Gu). No source read here gives how far the study's medications
or gene losses move AMP, O2, NAD+ or SAM in brain. What can be said from the graph: a perturbation whose response
runs through oxidative phosphorylation, the folate and methionine cycles, or NAD+ synthesis reaches these currency
nodes ("receive the response") and stops there.

**What it implies for A6.** *Confirmed, with a split.* The currency rule cuts three different things, and the
departure differs between them:

1. *Substrate edges of true cofactors* (11,017 on H). The rule's reason stands (item 22a: a proton that sent across
   3,329 reactions "would make every pair of reactions neighbours"). The physiological loss is second order where the
   pool is buffered; not examined further here.
2. *Regulator edges out of currency pools* (585 on H: `inhibits`, `activates`, `binds`; and the sensing part of
   `cofactor_of`, such as NAD+ onto sirtuins). These are few, specific and signed, and they are the sensors the
   question asks about. Cutting them is not what the rule's reason asks for: a regulator edge does not make every
   pair of reactions neighbours, it makes one pool readable by one protein.
3. *Nodes the rule tags that are not cofactors*: extracellular nucleotides at their own receptors (a transmitter's
   role, of the kind the owner's ruling of 13 October 2026 exempted: "it should also be consistent with other NTs"),
   and, on H, the degree-tagged tryptophan, arginine and carnitine.

### 3.2 The outside ion pools' true steady-state sensitivity

This is answered by two records already in the repository, and is not repeated here.

- **K+ (and the definition).** `docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md` derived the
  extracellular sensitivities from three models with an interstitial space and found: any model that gives the
  interstitium its exchange with a reservoir has a steady-state sensitivity of exactly 0, the exchange rate setting
  only the transient; the closed-space values (K+ about -0.2 per uA/cm2) are transient or slice values; and the
  measurements support the reservoir for K+ (interstitial K+ 3.2 mM against plasma 3.8 mM and held through
  hyperkalaemia, Jones and Keep 1987; clearance time constants of about 1 and 4 s, Ransom et al. 2000). Ruled weight 0
  on 7 November 2026. Read here as a further source for the mechanism: inhibition of the Na+/K+-ATPase isoforms
  "reduced post-stimulus clearance of K(+) transients", while Kir4.1 "enacted its spatial buffering only during a
  local [K(+)]o increase" and NKCC1 block did not change the removal rate (Larsen et al. 2014, abstract, which that
  record also cites).
- **Na+.** Pass DEPL of 12 December 2026 (`depletes_substrate_extracellular_sodium_2026-12-12.md`) proposes "held;
  what sets its level is not settled here", and narrows "held" to "not moved by pore flux; it does not mean
  independent of plasma".
- **Cl-.** Neither record has a measurement for the interstitial chloride pool: the 7 November record says its 0
  "rests on the blood-brain-barrier route that the models omit and the anchors document only for K+". Nothing read in
  this pass adds one. On H the extracellular neuronal chloride pool `NEURON_MAM01442e` sends no `substrate_of` edge
  (DEPL, D4), so the only route by which its value could matter is the `VM_c` edge at weight 0.

**What it implies.** *The weight 0 is the steady-state physiology for K+ and, by argument, Na+; for Cl- it is
unsourced.* The departure that remains is not the size of a neuronal current's effect on these pools (zero at steady
state, by mass balance and the reservoir) but that the pools are inputs nothing in the graph drives from the body side
(plasma, the barrier, glial clearance), which both records already state.

### 3.3 Options for the owner (Q9)

- **O-9a. Regulator edges out of currency pools.** (i) Keep the rule as it is (every outgoing edge dropped). (ii)
  Keep dropping `substrate_of` (and the catalytic part of `cofactor_of`) and let `activates`, `inhibits` and `binds`
  edges out of a currency node pass: 585 edges on H. This restores AMP onto AMPK, ATP onto the K_ATP reaction, O2 onto
  the prolyl hydroxylases and the purinergic receptors without making reactions neighbours through a hub. (iii) As
  (ii) for a named list of sensors only. (ii) is closer to physiology; its cost is that 432 of the 585 are BRENDA
  inhibitor rows of mixed quality, many measured at concentrations no cell reaches, so (iii) with the sensors of the
  table above is the conservative form. Under the analogy rule a sensor edge is built only where a source names that
  metabolite at that protein.
- **O-9b. Extracellular nucleotides.** Add extracellular ATP, ADP, UTP and UDP to the never-currency rule in the
  extracellular compartment only, as transmitters, consistently with the ruling of 13 October 2026. The name list is
  per name and not per compartment today, so this needs a per-compartment exemption (engineering).
- **O-9c. The degree rule's non-cofactors.** On the graph the build produces, list what the degree rule tags that the
  name list does not, and rule each: on H that is tryptophan, arginine and L-carnitine in the cytosol. The physiology
  read here says tryptophan must pass on (two sources). Arginine and carnitine were not read.
- **O-9d. Missing sensor edges** (bicarbonate onto `ADCY10`, SAM onto SAMTOR, extracellular Ca2+ onto `CASR`): curate
  them, each on its two sources, or leave them out and say so. One source each was read here.
- **O-9e. The outside pools.** Keep weight 0 (ruled); record that Cl- rests on argument alone; decide with DEPL's
  questions whether the pools get a body-side input.


---

**Continuation, 12 December 2026 (pass SETTLE-FIXED-REST).** The first pass was stopped after section 3. Sections 4 to
8 and section 0 below were written by a second pass on the same day, on Fable 5.2 (`claude-fable-5-2`, checked at its
first step), from the first pass's log, record and saved pages. Sections 1 to 3 are as the first pass wrote them. New
pages are in `<scratchpad>/fable_queue_1212/SETTLE-FIXED-REST_pages/`; the arithmetic of sections 4 to 6 is
`settle_fixed_quantities_and_pools_2026-12-12_checks_rest.py` (output beside it, blocks F6 to F8). Mechanisms are
named by target, receptor, carrier, enzyme or class; where a source names a treatment it is cited by PMID.

## 4. Q8. Shared pools (departure A5)

**The question.** "Each class's share of each shared pool's turnover."

**What is pooled, read from the code.** With cell-class weights and the linear-response encoder, every node of type
metabolite in Human-GEM compartment "e" is a pool node (`experiments/run_main_model.py:412`), shared by every class
but `all_cells`; at each round the pooled classes' copies are replaced "by their mean over those classes"
(`share_extracellular_pool`, `.mean(dim=2)`). The classes are 19: the 17 of
`brain_expression_descriptors.CELL_CLASS_OF_CLUSTER_TYPE` plus `serotonergic_neuron` and `medial_habenula_neuron`
(`siletti_cluster_classes.CLUSTER_IDS_OF_CLASS`). So each class's copy carries 1/19 = 5.3% of the pool, for every
pool. On graph H (the scratch hybrid build of 8 December 2026; not a release, not v5; counted 12 December 2026) 1,686
of 8,590 metabolite nodes are pool nodes, among them glutamate `MAM01974e`, dopamine `MAM01736e`, serotonin
`MAM02897e`, noradrenaline `MAM02617e`, histamine `MAM02124e`, acetylcholine `MAM01260e`, adenosine `MAM01280e`,
glutamine `MAM01975e`, lactate `MAM02403e`, glucose `MAM01965e` and K+ `MAM02200e`. A class's expression does not
enter the mean: a class weight is a gene's expression relative to that gene's top class
(`brain_expression_weights.py`), a measure of specificity that carries neither how many cells the class has nor how
much membrane they put in contact with the pool.

**What a share is.** A pool's settled level balances what the classes release into it against what they remove, so a
class has two shares, one of the release and one of the clearance, and they are usually held by different classes.
To first order the pool's fractional change is the sum over classes of each class's fractional change in release
times its release share, minus the same for clearance (derived in the analysis's C18; restated in block F6).

### 4.1 What the sources give, pool by pool

**Measured.**

| Pool | Release side | Clearance side | Source and copy read |
| --- | --- | --- | --- |
| Glutamate, forebrain | Neurons: the glutamate and glutamine cycle between neurons and astrocytes runs "close to 1:1" with oxidative glucose metabolism in rat cortex in vivo, so the pool's turnover is neuronal release returned through astrocytes | EAAT2 carries "about 95% of the total glutamate uptake activity in young adult forebrain tissue"; it is "predominantly expressed in astrocytes", with "about 10%" in hippocampal nerve terminals; EAAT1 is "selective for astrocytes"; EAAT3 is about 100 times scarcer than EAAT2. Deleting EAAT2 from astrocytes removed "∼80%" of the protein and of reconstituted uptake; deleting it from neurons left both "virtually unaffected" | Sibson et al. 1998 (abstract); Zhou and Danbolt 2013 (full text, PubMed connector); Petr et al. 2015 (abstract) |
| Glutamate, cerebellum | not read | EAAT2 is "six times less abundant than EAAT1 in the cerebellum": the carrier changes, the class (astrocytes, with Bergmann glia in the model's `astrocyte` class) does not | Zhou and Danbolt 2013 (full text) |
| GABA, hippocampus and cortex | not read (GABAergic neurons, by the transmitter's definition) | GAT1 is "mostly neuronal", GAT3 "selective for astrocytes"; in vivo GAT1 "is the major GABA transporter under baseline, quiescent conditions", and GAT3's part shows when GAT1 is blocked or under sustained depolarisation | Zhou and Danbolt 2013 (full text); Kersanté et al. 2013 (abstract; microdialysis within one transmitter) |
| GABA, thalamus | not read | "GAT1 was not found in terminals. All the immunolabeling was in astrocytes together with GAT3": the neuronal share is near zero | Zhou and Danbolt 2013 (full text) |
| Dopamine, dorsal striatum and accumbens | Dopaminergic terminals | The dopamine carrier: uptake "depends primarily on the DAT"; without it the lifetime of extracellular dopamine is 300 times longer; COMT's absence "did not influence dopamine overflow/decline in the dorsal striatum" | Morón et al. 2002; Jones et al. 1998; Yavich et al. 2007 (abstracts) |
| Dopamine, frontal cortex | Dopaminergic terminals | The noradrenaline carrier, on another class's terminals: uptake "depends primarily on the NET"; and "half of the dopamine decline in this brain region results from COMT-mediated enzymatic degradation" | Morón et al. 2002; Yavich et al. 2007 (abstracts) |
| Serotonin | Serotonergic terminals | The serotonin carrier for most of it: extracellular serotonin by zero net flux was 2.8, 9.4 and 18 nM in striatum and 1.4, 3.5 and 14 nM in frontal cortex with two, one and no copies of its gene. The rest is through organic cation carriers (OCT3, PMAT), which are "capable of clearing biogenic amines from extracellular fluid" and whose part grows when the serotonin carrier is reduced (OCT3 "is upregulated") | Mathews et al. 2004; Daws 2009; Baganz et al. 2008 (abstracts) |
| K+ | every active neuron | Na+/K+-ATPase isoforms, the astrocytic α2β2 "specifically geared for controlling [K(+)]o during neuronal activity"; Kir4.1 "only during a local [K(+)]o increase"; NKCC1 none | Larsen et al. 2014 (abstract); section 3.2 for the steady state |

**Class abundance.** The human brain holds about 86 billion neurons and 85 billion non-neuronal cells; in cortical
grey matter glia outnumber neurons "by a factor of <2", in the cerebellum neurons outnumber glia "by at least 25:1",
and the cerebellum holds 69 billion of the neurons against the cortex's 16 billion (Herculano-Houzel 2009, full text,
citing Azevedo et al. 2009, which was not read). No source read here gives the number of cells, or the membrane
area, of each of the model's 19 classes.

**Inferred (block F6).**

1. *The shares are nowhere near equal, and the dominant class differs between the two sides of one pool.* For
   forebrain glutamate the astrocytic share of uptake is 0.81 to 0.905 (0.95 of uptake through EAAT2, of which 0.80
   to 0.90 is astrocytic, plus the 0.05 that is not EAAT2, taken as astrocytic EAAT1: an assumption), 15 to 17 times
   the 1/19 the mean gives it, while the release share of astrocytes is small and that of excitatory neurons near
   one. For dopamine, serotonin, noradrenaline and histamine one class releases all of it (a share of 1 against
   1/19), and the same class's terminals clear most of it in some regions and not in others.
2. *The size of the error.* If the astrocytic carrier's activity halves and the astrocytic share of clearance is
   0.9, the pool rises by 82% (exact, first-order clearance) or 45% (linearised, share-weighted); a mean over 19
   copies, one of which moved, gives 2.6%. The analysis's test case (0.9 against 0.5, two classes) understated the
   gap, because the model has 19 classes and not two.
3. *The serotonin carrier's share from the gene-dose series.* If release were unchanged and clearance first order,
   the level without the carrier (6.4 and 10 times the wild type) puts its share of clearance at 0.84 in striatum and
   0.90 in frontal cortex. That reading is not safe: the same share predicts a rise of 1.7 to 1.8 times with one copy,
   and 3.4 and 2.5 times were measured (errors of the wild-type values are large: 2.8 +/- 1 nM), and the dopamine
   carrier's absence is known to change release and content as well (release down 75%, content down 95%). So the
   0.84 to 0.90 is a lower-confidence figure, and the adaptation is A1's and C5's matter.
4. *The shares depend on the region.* Dopamine's clearance is the dopaminergic class's own carrier in striatum and
   the noradrenergic class's carrier plus an enzyme in frontal cortex; GABA's neuronal share is most of it in
   hippocampus and near zero in thalamus; glutamate's carrier changes between forebrain and cerebellum. One pool node
   per metabolite cannot hold both sets of shares, which is choice O14 (regions, decision 9.136) and not a property
   of the weights.

**Not settled by anything read here.** The cell that holds COMT in frontal cortex; the class shares for noradrenaline,
histamine, acetylcholine, adenosine, glycine, lactate, glucose and glutamine (glutamine's direction is the reverse of
glutamate's, astrocytes releasing and neurons taking up, by the cycle Sibson et al. measure, but no share was read);
cell number or membrane area per model class; the dopamine carrier's heterozygote values (Jones et al. 1998 full
text: Europe PMC answered 500 on seven tries and the PubMed connector had no full text).

### 4.2 What it implies for A5

*Confirmed, and sized larger than the analysis's example.* Three separate things are wrong with the equal-weight
mean, and they have different remedies:

1. **The weights.** A class's weight in a pool should be its share of the pool's turnover, which the sources put at
   0.8 to 1 for one class and near 0 for most of the other 18. The equal mean dilutes the dominant class's change
   about 15 to 19 times and credits a class that neither releases nor clears the metabolite with 1/19 of the pool.
2. **One weight per class is not enough.** Release and clearance have different shares, so a class's weight depends
   on which of the pool's edges the change arrived through. The form that carries this is the one C18 names: the
   mean taken over fluxes (each class's `product_of` and `substrate_of` messages into the pool, each weighted by
   that class's share of that reaction's flux) and not over the classes' settled copies.
3. **The share is already half-present in the graph.** A reaction's class weight says which classes run it (a reaction
   whose gene rule is `SLC1A2` takes its weight from that gene's class expression; the value was not read here). What the weight lacks is the class's size: relative expression
   times the class's abundance, or membrane area, in the tissue. That product is a computed quantity (expression
   from the atlas already used, abundance from a cell census), not a learned one.

### 4.3 Options for the owner (Q8)

- **O-8a. The weights.** (i) Keep the equal mean and state the limit. (ii) Weight each class's flux into a pool by
  the class's share of that reaction, computed as class expression of the reaction's gene rule times class
  abundance, normalised over the pooled classes; no learned parameter. (iii) As (ii) with sourced shares overriding
  the computed ones where a source measures them (the rows of the table above), both recorded, in the way the
  uniform-method rule asks where a better-sourced value exists for only a few populations: the computed share is the
  uniform one, the sourced one sits beside it. (ii) is the closest that is uniform across pools; it needs a
  per-class abundance, which nothing read here supplies and a further pass would have to source (the atlas's own
  cell counts per cluster are one candidate and are sampling counts, not tissue abundances; say so if used).
- **O-8b. Where the mean sits (O13).** On the fluxes before the bend, as C18 derives, which is also what lets
  release and clearance carry different shares. This is an amendment: the registration says "P being the
  extracellular pool's mean" and the analysis lists turnover weights among the additions.
- **O-8c. Which nodes are pools.** Today every extracellular metabolite is pooled across all 19 classes (1,686
  nodes on H). The physiology read here supports pooling for transmitters, K+ and the cycle's glutamine. Whether a
  metabolite that only one class touches gains anything from the pool, and whether `vascular` and
  `ependymal_choroid` share the neuropil's interstitial pool at all, were not examined; a count on v5 of pool nodes
  with edges from one class only would say how many pools the question even concerns.
- **O-8d. Regions.** Leave to 9.136; record there that the pool shares are one of the quantities a regional pool
  would carry (dopamine in striatum against frontal cortex is the sourced case).

## 5. Q7. Class routing and the bottleneck (departure A4, choice O5)

**The question.** "Whether cell classes differ in the relative expression of opposing inputs enough to reverse a net
response; whether an expression-limited step is a requirement (a minimum) or a capacity (a ceiling); whether each
step's throughput scales with its expression."

**What is decided, read from the code and the registration.** One adjacency serves every class; a class's weights
enter as b(t) = "max over routes to t of min over nodes n on the route of w(n)", one positive number per node and
class, which multiplies the settled state (as built) or sits "inside the loop" at a place not stated (37f (6)). The
rule is the owner's of 13 October 2026 ("min along the path makes WAY more sense to me. do that so it aligns with the
physiology"), chosen against a product along the path. A class weight is a gene's RNA expression in the class
relative to the gene's top class; a reaction takes its gene rule's value (minimum over "and", maximum over "or"), a
complex its limiting member (decision 4.2).

### 5.1 Whether classes differ in opposing inputs enough to reverse a net response

**Measured.**

- *Striatum, one transmitter, two receptors, two cell populations, opposite responses.* "the differential effects
  of dopamine on striatonigral and striatopallidal neurons are mediated by their specific expression of D1 and D2
  dopamine receptor subtypes, respectively" (Gerfen et al. 1990, abstract); "dopamine D1 receptor signaling enhances
  dendritic excitability and glutamatergic signaling in striatonigral MSNs, whereas D2 receptor signaling exerts the
  opposite effect in striatopallidal MSNs" (Surmeier et al. 2007, review, abstract); and, by a third method,
  translating-ribosome profiling, "two morphologically indistinguishable, intermixed subclasses of medium spiny
  neurons display vastly different translational profiles" (Heiman et al. 2008, abstract).
- *Cortex, one transmitter, two receptors, two projection classes.* Serotonin inhibited 84% of layer 5 pyramidal
  neurons of mouse medial prefrontal cortex through the 5-HT1A receptor and excited 9% through the 5-HT2A receptor;
  callosal neurons were excited or biphasic, and corticopontine neurons "were universally inhibited" (Avesar and
  Gulledge 2012, abstract). One source for the projection classes; no second was read.
- *Cortex, the same transmitter, a third receptor, in a population of another model class* (added 12 December 2026
  from the check of substance, finding B2, which read both abstracts; re-read here). In rat neocortical slices "The
  5-HT3A receptor subunit was expressed selectively in a subset of GABAergic interneurons coexpressing
  cholecystokinin (CCK) and vasoactive intestinal peptide (VIP)", and in those interneurons "serotonin induced fast
  membrane potential depolarizations by activating an inward current that was blocked by the selective 5-HT3R
  antagonist tropisetron" (Férézou et al. 2002, abstract). A review of the prefrontal cortex says the 5-HT1A, 5-HT2A
  and 5-HT3A receptors "are selectively expressed in distinct populations of pyramidal neurons and inhibitory
  interneurons" (Puig and Gulledge 2011, review, abstract). So serotonin depolarises a population of cortical
  interneurons through a pore and hyperpolarises most layer 5 pyramidal neurons through 5-HT1A (Avesar and
  Gulledge, above). Limits: the 5-HT3A population is a subset of the interneurons; rat and mouse, slices; abstracts
  only; the two measurements are from different laboratories and species and are compared for sign alone.
- *A carrier's expression can set the sign with no opposing receptor at all.* The change of GABA-A responses "from
  depolarizing to hyperpolarizing is coupled to a developmental induction of the expression of the neuronal
  (Cl-)-extruding K+/Cl- co-transporter, KCC2", and cutting its expression "produces a marked positive shift in the
  reversal potential of GABAA responses in functionally mature hippocampal pyramidal neurons" (Rivera et al. 1999,
  abstract). This is between maturity states, not between adult classes; whether adult classes differ enough in
  chloride carriers to reverse the response was not read.
- *One gene's loss, different sizes in different classes, through parallel isoforms.* With one or no copy of the
  gene for Nav1.1, "The sodium current density was, however, substantially reduced in inhibitory interneurons ...
  but not in their excitatory pyramidal neurons" (Yu et al. 2006, abstract): the same seed runs through a route that
  is the main one in one class and a minor one in another.

**On graph H** (scratch build of 8 December 2026; not v5; read 12 December 2026) the striatal case is present as
routes: dopamine `MAM01736e` `binds` `GENE:DRD1` and `GENE:DRD2`; `GENE:DRD1` `couples_primary` to `GENE:GNAS` and
`GENE:GNAL`, `GENE:DRD2` to `GENE:GNAI3`, `GENE:GNAO1` and `GENE:GNAZ`; and `GENE:ADCY5` receives 7
`g_alpha_regulates_effector` edges. The serotonin case likewise (`GENE:HTR1A` to the Gi and Go alpha subunits,
`GENE:HTR2A` to `GENE:GNAQ` and `GENE:GNA14`); serotonin `MAM02897e` also `binds` `GENE:HTR3A` and `GENE:HTR3B` on H
(read 12 December 2026 for the correction below; whether the 5-HT3 and the 5-HT1A routes both reach `VM_c`, and with
opposite signs, was not traced). 4,619 of H's 36,896 nodes have in-edges of both signs, which bounds where a reversal
could occur at all.

**Inferred.**

1. *Yes for the mechanism: the analysis's example S23 is the striatal case.* T is the cyclase (or cyclic AMP), X the
   route through the D1 receptor and the stimulatory G protein, Y the route through the D2 receptor and the
   inhibitory one. The decided form gives b (w_X - w_Y) with b positive and the w shared, so one sign for every class.
2. *Two of the three sourced reversals lie inside one of the model's classes.* The two kinds of medium spiny neuron
   are one class, `medium_spiny_neuron` (HPA's "medium spiny neurons (msn)" and "msn-like neurons"), and the two
   layer 5 projection classes are both in `excitatory_neuron`. So for these two cases the departure is A12's
   (heterogeneity inside a class) before it is A4's: a class-conditioned route could not separate populations the
   classes pool.
3. *One sourced reversal lies between two of the model's classes, so the sign part of A4 is live on the present
   class list.* (Corrected 12 December 2026 after the check of substance, finding B2. As first written this item
   read "Between the model's 19 classes no reversal was read"; that rested on the two cases above, and neither pass
   had searched for a between-class case.) Serotonin depolarises 5-HT3A-expressing cortical interneurons (Férézou et
   al.) and inhibits 84% of layer 5 pyramidal neurons through 5-HT1A (Avesar and Gulledge): the first population is
   in `cortical_interneuron` (HPA's "mge derived interneuron" and "cge derived interneurons" map to it in
   `CELL_CLASS_OF_CLUSTER_TYPE`; which of its cluster types hold the VIP and CCK cells was not checked), the second
   in `excitatory_neuron`. In graph terms two routes from one pool node, serotonin `binds` the 5-HT3A receptor (a
   pore into `VM_c`) and serotonin `binds` the 5-HT1A receptor (Gi/o, then a potassium conductance into `VM_c`),
   would meet at one node with opposite signs and class weights that cross between the two classes. Limits, stated:
   the depolarised population is a subset of its class, so the class's net response is not sourced; both sources are
   abstracts; one case, one transmitter; and whether the built routes do converge with those signs, and for how many
   nodes and class pairs the weights cross, is a count on the built graph and its class weights that could not be
   taken here (no v5 graph; H carries no per-class weights). **No further search was made.** Candidates named by
   the check and not tried by either pass or by this correction: acetylcholine (muscarinic and nicotinic receptors
   across pyramidal neurons and interneurons), dopamine at striatal cholinergic interneurons against spiny neurons,
   noradrenaline's alpha-2 and alpha-1 receptors across classes.

### 5.2 Requirement or capacity, and whether throughput scales with expression

The sources give a different answer for each kind of step, and none of them is a multiplier on the node's
deviation.

**Measured.**

| Kind of step (graph form) | What the amount of protein does | Source and copy read |
| --- | --- | --- |
| Enzyme in a metabolic chain (`catalyzed_by`; a reaction's gene rule) | Flux responds to one enzyme by a sensitivity coefficient, and "the sum of all such coefficients equals unity", which "results in the individual coefficients being small"; "A reduction to 50% activity in the heterozygote ... is therefore not expected to be detectable in the phenotype". The assumption that one key enzyme controls a pathway's flux "is flawed". With one copy of the gene for tryptophan hydroxylase 2, brain serotonin "was reduced to a much lesser extent and the only brain region for which the difference reached significance was the RR with a 21.8% reduction" | Kacser and Burns 1981 (abstract); Fell and Thomas 1995 (abstract); Gutknecht et al. 2012 (full text, PubMed connector) |
| Receptor (`binds` onto a receptor gene, then its coupling edges) | Number sets sensitivity before it sets the maximum. After irreversible loss of receptors to 0.37, 0.17 and 0.058 of the pool, the agonist's half-maximal dose moved 2.8, 4.8 and 11.3 fold while the maximal response was 100, 77 and 58%; "maximal and half-maximal responses were calculated to require occupancy of 30 and 3.8% of the total receptor pool". The operational model makes the efficacy term "the 'transducer ratio', tau", equal to "[R0]/KE", proportional to receptor number | Meller et al. 1987 (abstract; striatal dopamine autoreceptors, rat); Black and Leff 1983 (abstract) |
| Channel (a pore reaction's conductance edge into `VM_c`) | Current density follows channel number where that isoform carries the current (interneurons, above) and does not where a parallel isoform carries it (pyramidal neurons) | Yu et al. 2006 (abstract) |
| Carrier clearing a pool (`substrate_of` from an extracellular pool) | The capacity is far from used: at ambient glutamate "<0.1% of the glutamate transporter molecules are expected to be actively transporting", and mice with "a 59% decrease in EAAT2 protein" show no apparent abnormality while its complete loss gives "lethal spontaneous seizures". Yet the level it clears follows its amount: extracellular serotonin rose 3.4 and 2.5 fold (striatum, frontal cortex) with one copy of the serotonin carrier's gene | Zhou and Danbolt 2013 (full text); Tanaka et al. 1997 (abstract); Mathews et al. 2004 (abstract) |
| RNA to protein to function (what a class weight is measured in) | "the cellular abundance of proteins is predominantly controlled at the level of translation" (cultured mammalian cells); and protein share is not functional share either: neuronal EAAT2 is about 10% of the protein and its deletion cut synaptosomal uptake capacity 40%, "greater than expected based on their relative protein expression" | Schwanhäusser et al. 2011 (abstract); Petr et al. 2015 (abstract) |

**Inferred (block F7).**

1. *Chain enzymes: a capacity with excess, hyperbolic, not proportional.* For a linear chain at steady state,
   cutting one step to a fraction f of its activity leaves J'/J = 1 / (1 + C (1/f - 1)), C being that step's control
   coefficient (derived here from flux = driving force over the sum of the steps' resistances; the coefficients sum
   to one, as Kacser and Burns state). At f = 0.5 this is 0.91 for C = 0.1 and 0.99 for C = 0.01; the tryptophan
   hydroxylase result (0.78 or more kept at f = 0.5) puts that step's C at 0.28 or less, taking the level as a proxy
   for the flux. Throughput becomes proportional to expression only when f is well below C.
2. *What the limiting-step rule gets right.* Against the product it replaced, it is exact where every step of a
   chain is cut by the same fraction: all resistances rise together, and the flux falls by that fraction once, not
   once per step (0.5 for two steps at 0.5, where a product gives 0.25; the encoder's comment on its
   `"limiting_step"` option, "five reactions each at 2 percent of capacity pass about 2 percent of the flux", is this
   case: `mechanistic_pathway_learning/models/linear_response_encoder.py`, line 342, a code comment that attributes
   the sentence to nobody, and not the owner's words, which are the "min along the path" ruling quoted at the head
   of this section). So the analysis's series example, which set 0.25 as
   the physiological value "under a premise that needs a Fable pass", has the premise fail: series steps do not
   multiply.
3. *What it gets wrong, with sizes.* (a) A single low step is charged in full, as if its control coefficient were
   one: at f = 0.02 the rule gives 0.02, the chain gives 0.17 at C = 0.1 and 0.67 at C = 0.01. Class weights of a
   few per cent are common (a gene at a fiftieth of its top class), so this is the usual case and not the edge. (b)
   Parallel routes add by their resting flux shares, sum of s f, where the rule takes the largest f: equal shares at
   0.4 each give 0.4 by either (the analysis's 0.8 against 0.4 counted absolute capacities, not fractions of rest),
   but a route holding 0.9 of the flux cut to 0.02 beside a 0.1 route left whole gives 0.12, where the rule gives 1.
   (c) It cannot change a sign (5.1).
4. *Receptors: number scales the slope and keeps the ceiling.* A hyperbolic transducer fitted to one of Meller's
   numbers (half-maximal response at 3.8% occupancy, so tau = 24.3) predicts their other six: shifts of 2.5, 4.9 and
   10.5 fold (measured 2.8, 4.8, 11.3) and maxima of 94, 84 and 61% (measured 100, 77, 58). The initial slope is
   proportional to receptor number; the maximum barely moves until most receptors are gone. In the terms of choice
   O5 that is N(b x), the multiplier before the bend, and not b N(x), which would cut the ceiling in proportion and,
   as the analysis found, also moves the floor to -b.
5. *The state is a fractional change from the class's own rest, and expression is not a multiplier on that.* A class
   with a tenth of a receptor or an enzyme has a rest that already reflects it; its fractional response to a given
   fractional input is not ten times smaller (for a saturable step it is, if anything, larger, being less
   saturated). What is ten times smaller is that route's weight among the inputs of whatever it feeds: its share at
   a convergence node (5.1), at `VM_c` (a conductance share) or at a shared pool (section 4). The two readings agree
   at the ends, a weight of 0 (the route is absent in that class) and of 1, and differ between them. So the
   physiological place of a class's expression is the share an edge carries at its target in that class, which is
   also what lets a net sign differ between classes; S23's route-weighted answer, +0.60 and -0.60, is the
   share-normalised form on the analysis's assumed route weights, a test example and not a share computed from any
   expression table. **What such a share can be formed from** (added 12 December 2026 after the check of substance,
   finding B4). A class weight is w_k(g) = x_k(g) / (max_j x_j(g) + 1), a gene's nCPM in the class over that gene's
   own highest class plus a half-saturation (`mechanistic_pathway_learning/graph/brain_expression_weights.py`). It
   is a scale per gene: two different genes each at their top class both carry about 1, whatever their abundances.
   Normalising class weights over a target's in-edges, which come from different genes, therefore compares numbers
   that are not on one scale. This is the uniform-method rule's case, a quantity compared across populations (here
   across genes) by one method, and it applies to a convergence node and to `VM_c`; it does not arise at a pool,
   where one reaction's gene rule is compared across classes (section 4). A share at a convergence node needs
   expression on one scale across genes (the raw nCPM is the nearest the table holds, with the ambient RNA that the
   relative form was chosen to set aside), and even then RNA share is not functional share (the last row of the
   table above); at `VM_c` it needs conductances.
6. *A requirement exists too, and the code already has it where it belongs.* An obligate subunit or an "and" in a
   gene rule is a conjunction, a minimum over members, taken on the raw expression before the relative weight
   (decision 4.2; `evaluate_gene_rule`). No source was read here for it; it is the stoichiometry of a complex.

**Not settled by anything read here.** Control coefficients for the graph's own reactions (none is sourced, so
formula 1 cannot be built as it stands); whether adult neuron classes differ in chloride carriers enough to flip the
GABA-A edge; how far a class's RNA share tracks its functional share for the study's targets (one counter-example
read, Petr et al.); Fell 1992 and Heinrich and Rapoport 1974, the two standard accounts of control analysis beside
Kacser and Burns, which have no abstract in either index and were not read.

### 5.3 What it implies for A4 and O5

*A4 is confirmed for the mechanism, for sign and for size.* Expression as one positive number per node cannot give
the striatal or the cortical reversals. The striatal one and the one between layer 5 projection classes sit inside
single model classes and are A12's before they are A4's; the one between cortical interneurons and pyramidal neurons
sits between two model classes, so the sign part of A4 is live on the present class list for at least one sourced
case, and was not searched further (5.1 item 3). How much of the graph it touches waits on the count on v5 (O-7f).
The size error (items 3 and 5 above) is live as before. (Corrected 12 December 2026, finding B2 of the check of
substance: this paragraph first said the sign part "waits on a count on v5 or on a finer class list".) *The premise
the analysis flagged is answered:* throughput does not scale with expression step by step along a
series chain (the product was rightly dropped); it does scale for a receptor's sensitivity, a channel's conductance
and a carrier's rate constant, each of which acts as a share at its target. *For O5:* of the two placements of a
multiplier, N(b x) matches the receptor measurement and keeps the floor; b N(x) matches none of the step kinds read.

### 5.4 Options for the owner (Q7)

- **O-7a. Where a class's expression enters.** (i) Keep one multiplier per node and class and state the limit. (ii)
  Enter it as a per-class share on each edge: an in-edge's weight in class k is the shared weight times the source's
  class's expression, normalised over the target's in-edges of that relation in that class. It adds no learned
  parameter and has the form of S23's signs and of the conductance and pool shares of sections 2 and 4; it is an
  amendment of the class-weight rule, and under 9.168 it is the place a typed operator would read expression.
  **What it needs, corrected 12 December 2026 after the check of substance, finding B4** (this option first said
  the share "is computed from the expression table already used", with the source's class weight as the factor):
  the expression that enters has to be on one scale across the genes that feed the node. The present class weight
  is not: it is each gene's expression relative to its own top class, so normalising it across a node's in-edges is
  not a share. The option therefore needs an absolute expression quantity on one scale across genes (raw nCPM from
  the same atlas is the candidate, with its ambient RNA; under the uniform-method rule one such quantity for every
  gene compared), which the model's weights do not hold in that form today, and for a functional share a
  transduction weight nothing read here supplies. At `VM_c` the share is of conductance and needs conductances, not
  expression alone. For pools the form holds on the present weights, with abundance (O-8a (ii)). (iii) As (ii) only
  at nodes with in-edges of both signs (4,619 on
  H), where a sign can turn.
- **O-7b. The minimum.** Keep the minimum where the physiology is a conjunction ("and" rules, complexes: as ruled
  in decision 4.2), and keep it along a series chain in preference to a product (ruled 13 October 2026; the sources
  read here agree with that choice). State as a limit that it charges a single low step in full; the correction
  needs control coefficients nobody has sourced, so no build is proposed for it.
- **O-7c. Parallel routes.** (i) Keep the maximum over routes. (ii) Where routes are parallel reactions with gene
  rules joined by "or", or parallel pores into `VM_c`, use the share-weighted sum of O-7a (ii), with the inputs
  that option needs (one scale across genes; conductances at `VM_c`). The size of the difference is item 3 (b).
- **O-7d. The place of the multiplier, if one stays (O5).** N(b x), before the bend: keeps the floor at -1 and the
  sourced ceiling, and is what receptor number does. Not b N(x).
- **O-7e. Sub-populations inside a class.** Two of the three sourced reversals need `medium_spiny_neuron` split by
  pathway and `excitatory_neuron` split by projection to be representable; the third (serotonin at cortical
  interneurons against pyramidal neurons) lies between two present classes and is O-7a's and O-7f's matter, though
  the depolarised interneurons are themselves a subset of their class. For the two within-class cases, either record
  them under A12 as a stated limit,
  or ask whether the atlas's clusters separate the two kinds of medium spiny neuron (a question for the class list
  of item 37b and decision 9.155, not ruled here).
- **O-7f. A count on v5.** For every node with in-edges of both signs, the number of class pairs between which the
  expression-weighted balance of its positive and negative in-routes changes sign. Engineering once v5 and its class
  weights exist; it says how much of A4's sign part is live on the present classes beyond the one sourced case
  (serotonin's 5-HT3A and 5-HT1A routes into `VM_c`, which the count should name). The balance needs the opposing
  routes' weights on one scale across genes, which the present class weights are not (O-7a).

## 6. Q20. Slopes (choice O3)

**The question.** "The physiological range of steady-state slopes, to supply 37g's bound."

**What the bound is for, read from the registration.** 37f (5) removes the 0.9 clamp on the relation gains; 37g says
"A learned parameter is clamped to whatever bound its own evidence supplies, and one with no bound of any kind stays
fixed", the clamp "enforced by a bounded transform". As built a gain is a maximum times tanh or sigmoid, so below one
in magnitude if only the 0.9 goes; the analysis's O3 asks what range physiology supports. Since then 9.167 has ruled
saturation onto the edge with its constant sourced (K and S0), and 9.170 has ruled when an edge parameter may be
learned (a sourced bound is its first condition).

**What a slope is here.** The encoder's state is a fractional change from rest, so an edge's slope at rest is the
log-log slope of its target on its source with the target's other inputs held: an elasticity. A system's slope
(what a whole loop does to a perturbation) is a different quantity, made by the loop from the edges' slopes. A
relation gain multiplies edges, so the range it needs is the first kind; the second is reported to show what the
loop must be able to produce. Block F8 holds the arithmetic.

### 6.1 Edge slopes, by mechanism

| Mechanism (relation types it appears as) | Slope at rest | Basis and copy read |
| --- | --- | --- |
| One binding step: a substrate at an enzyme or a carrier, a ligand at a single-site receptor (`substrate_of`, `binds`) | 1 / (1 + S/K): between 0 and 1, never above. 0.99 at S/K = 0.01, 0.5 at 1, 0.09 at 10 | Derived (9.167's e). Sourced operating points: ambient glutamate at "0.1-0.2% of the reported K_m values" (slope 0.998; Zhou and Danbolt 2013, full text); oxygen at the prolyl hydroxylases, Km "slightly above its atmospheric concentration" (slope near 1; Hirsilä et al. 2003, abstract); tryptophan at its hydroxylase, where serotonin follows physiological changes of tryptophan (slope well above 0; Fernstrom and Wurtman 1971, abstract) |
| Cooperative binding: agonist at a ligand-gated channel (`binds`, then the pore) | n / (1 + (S/K)^n): up to the Hill coefficient n at low occupancy, n/2 at half. Sourced n from 0.5 to 3.4, so slopes up to 3.4 | The repository's checked rows (`docs/records/2026-11/item37e_pass_check_2026-11-28.md`, rows 1 to 8, 37, 38: GABA-A 0.5 to 1.5, nicotinic α4β2 1.2, glycine 1.7 and 3.4, 5-HT3A 3.0), with the preparations and the disagreements recorded there |
| One covalent-modification step (`activates`, `inhibits` between signalling proteins) | No measured per-step slope was read. In theory 1 or below while the modifying enzymes work in their first-order range, and above 1 with no upper limit as they near saturation | Modifying enzymes outside first-order kinetics give "much larger percentage changes ... equivalent to that of allosteric proteins with high Hill coefficients" (Goldbeter and Koshland 1981, abstract; theory, one modification cycle); such responses "are commonplace in cell signaling" (Ferrell and Ha 2014, review, abstract). The measured 4 to 5 of a kinase cascade is the slope of three tiers end to end and is under 6.2, not here |
| Enzyme or channel amount onto its own rate (`catalyzed_by`; a pore's conductance) | Exactly 1 for the step alone | Rate proportional to catalyst at fixed substrate (definition); current density follows channel number (Yu et al. 2006, abstract) |
| A pool set against a saturable consumer (`product_of` into a pool that a near-saturated step drains) | 1 / (1 - ρ), ρ the consumer's saturation: 1.25, 2, 10 at 0.2, 0.5, 0.9; no upper limit | Derived (the analysis's open-choices check). A measured instance above one in size: extracellular serotonin against the amount of its carrier, -1.3 (frontal cortex) and -1.75 (striatum) at one gene copy (Mathews et al. 2004, abstract; adaptation included) |
| Voltage onto a gated population (`voltage_gates` from `VM_c`) | Availability of Nav1.6 at rest: -3.3% per mV. Activation: +17% per mV at a 6 mV slope factor; +45% per mV at the limiting slope of 12 charges | Midpoint and slope from the repository's checked rows (section 1.3); "a minimum of 12 charges must function in the activation gating" (Hirschberg et al. 1995, abstract; skeletal muscle channel in oocytes, so recorded as an oocyte value under the uniform-method rule) |
| A hormone onto the release of its trophic hormone (a negative regulatory edge of an endocrine axis) | -4.4 to -6.8 across the normal range | "log TSH = 2.56 - 0.022 FT4I" at steady state, normal TSH 0.39 to 4.6 mU/L (Spencer et al. 1990, abstract; the logarithm taken as base 10, an assumption); a later analysis of 3,223 and 6,605 patients finds "the correlation's gradient varies with thyroid function" (Hoermann et al. 2010, abstract), so the slope is not one number |
| Ion pools and pores onto `VM_c` | Below 1 by construction: conductance shares that sum to one | 9.112's row; section 2 |

**In state units the voltage rows are owed.** 37f leaves "the two-sided bound on `VM_c` in state units" to be computed
"once item 37 is built". If the unit were the fractional change of a 72.6 mV rest, the three voltage slopes would be
about 2.4, 12 and 33 in size (block F8, marked conditional); they are given per mV until the unit exists.

### 6.2 System slopes: what loops do to the edge slopes

**Measured.**

- *Far below one, by distributed control.* A flux's sensitivity to one enzyme is small because the coefficients sum
  to one (Kacser and Burns 1981); tryptophan hydroxylase 2 at half leaves the level at 0.78 or more (Gutknecht et
  al. 2012): a system slope of 0.28 or less on an edge whose own slope is 1.
- *Far below one, by feedback.* Without the dopamine carrier the lifetime of extracellular dopamine is 300 times
  longer and the level 5 times higher (Jones et al. 1998): a log-log slope of 0.28, where an open pool would give 1.
- *Zero.* Perfect adaptation, where it holds, is a system slope of exactly zero; which nodes have it is Q18's and
  the integrator passes' matter and is not repeated here.
- *Above one.* The endocrine edge above (4 to 7) sits inside a negative loop and is the loop's forward gain, not its
  closed-loop slope; the serotonin level's slope on its carrier (1.3 to 1.75) is a closed-loop value above one.
- *Above one, through a cascade of steps.* The mitogen-activated protein kinase cascade is "a highly conserved series
  of three protein kinases", and "The stimulus/response curve of the MAPK", the third kinase, against the stimulus
  at the first "was found to be as steep as that of a cooperative enzyme with a Hill coefficient of 4-5", in
  *Xenopus* oocyte extracts; the authors' own account is that "the cascade arrangement has unexpected consequences"
  and that no enzyme in it was assumed cooperative (Huang and Ferrell 1996, abstract). In the graph each tier is an
  edge or more, so by the definition above this is a system slope: what three or more edges in series make between
  them. The abstract gives no slope for a single tier. (Corrected 12 December 2026 after the check of substance,
  finding B1: this figure was entered in 6.1 as the slope of one `activates` or `inhibits` edge.) Unlike the steps of
  a chain that carries one flux (5.2), the tiers of such a cascade do multiply: each tier's product is the next
  tier's catalyst.

**Inferred.** A negative loop of gain L divides an edge's slope by 1 + L; a positive loop of gain L below one
multiplies it by 1 / (1 - L), which has no upper limit as L nears one, and at L of one or more the loop has no steady
state without a ceiling (B7). So the system slopes physiology shows, from 0 through about 0.3 to above 1, do not
bound the edge slopes; and edge slopes of 3 to 7 are physiological on edges that sit inside negative loops.

### 6.3 What it implies for O3 and 37g

1. *A bound below one is not the physiology.* Sourced edge slopes above one in size: 3.0 and 3.4 at ligand-gated
   channels, 4.4 to 6.8 on an endocrine feedback edge. (The kinase cascade's 4 to 5 is not in this list: it is a
   system slope over three tiers, 6.2. The finding does not need it; the Hill coefficients of 3.0 and 3.4 from the
   repository's checked rows suffice.) So the transform as built
   (tanh or sigmoid with no factor) excludes measured values as well as the exact one B3 needs. *O3's finding is
   confirmed.*
2. *There is no one physiological range of slopes to hand to 37g.* The range is set by the mechanism, and inside
   a mechanism by the operating point (S/K). Single-site steps are in (0, 1]; cooperative ones in (0, n] with n
   sourced per receptor; catalyst onto rate is 1; a pool against a saturable consumer has no upper limit.
3. *Where 9.167's plan sources the edge's constant, the slope is already supplied, and the gain has nothing left to
   stand for.* The slope at rest of a Michaelis-Menten edge is its e, fixed by K and S0; of a Hill edge, by n, K and
   S0 (37e's rows); of a `voltage_gates` edge, by the sourced Boltzmann curve. On those edges a relation gain other
   than 1 would rescale a sourced slope, so 37g's "stays fixed", read with the gain at 1, is also the closest to
   physiology there.
4. *Slopes above one at pools come from the balance, not from a gain.* 1 / (1 - ρ) is what a pool does when its
   drain saturates; with the drain's saturation on its own `substrate_of` edge (9.167) and a balance at the pool
   (one of 9.168's typed operators) it arises in the loop. A gain bound has no need to reach it.
5. *What is left for a bound is the relation types with no sourced edge map*: the regulatory edges (`activates`,
   `inhibits`, `regulates_transcription_of`, the coupling relations). For these the sources read give no per-edge
   figure at all, neither an upper one nor a typical one. The cascade's 4 to 5 is what three tiers do together, so it
   cannot serve as one edge's bound: a bound of 5 on each edge would admit 5 x 5 x 5 = 125 across the three tiers
   the source measured at 4 to 5 in all. (If the three tiers were equally steep, each would be the cube root, about
   1.6 to 1.7; nothing read here says they are, so that is arithmetic and not a sourced per-edge slope.) What one
   modification step can do is Goldbeter and Koshland's theory: above 1 only near saturation, with no upper limit.
6. *A bound on gains is not what keeps loops stable.* Negative-loop forward slopes of 4 to 7 are physiological, so
   a range chosen to make the round a contraction would exclude them; that is the reason 9.157 builds a root-finder.
   Positive loops are held by ceilings and by 37f's "Only stable roots enter a prediction", not by the gain range.

**Not settled by anything read here.** A typical (not maximal) slope for regulatory edges in neurons; any slope
for `regulates_transcription_of`; any measured slope of a single covalent-modification step (the per-tier Hill
coefficients of Huang and Ferrell 1996, if it reports them, would be in its full text, which was not obtained:
section 7); whether the
cascade's end-to-end steepness measured in oocyte extracts holds in neurons (one system read; a second source in a
neuronal preparation is owed); the unit of `VM_c`.

### 6.4 Options for the owner (Q20)

- **O-20a. Gains on edges whose map is sourced** (9.167's plan; 37e's Hill and Boltzmann rows). (i) Fixed at 1, the
  slope being the sourced one. (ii) Learned inside the spread of the edge's own sources (two sourced K values give a
  bound), and only where 9.170's criterion admits the edge. (i) is 37g read literally and adds nothing learned.
- **O-20b. Gains of relation types with no sourced map.** (i) Fixed at their starting value (37g: no bound, so
  fixed). (ii) A bounded transform on (0, m) with m per mechanism, where a per-edge figure is sourced: 1 for
  single-site binding, the largest sourced Hill coefficient for ligand-gated channels (3.4). For regulatory edges
  (`activates`, `inhibits`, the coupling relations) no per-edge figure is sourced, so under 37g they stay fixed as in
  (i) until a per-step slope is sourced. Whichever is taken, the range has to include 1 (B3) and the sign stays the
  relation's. (As first written on 12 December 2026 this option gave regulatory edges a bound of 5, and an option
  (iii) gave one range (0, 5) to every such type; both took the three-tier cascade's 4 to 5 as one edge's slope and
  are withdrawn after the check of substance, finding B1.)
- **O-20c. Record what the bound is not for.** Stability of positive loops rests on ceilings and the stable-root
  rule; the gain range is set by evidence about slopes alone.
- **O-20d. Voltage.** Hold the `voltage_gates` slopes as the sourced curves per population (no gain), and convert
  the per-mV figures of 6.1 when `VM_c`'s unit is built.
- **O-20e. Sources owed** before any of the figures above 1 is registered as a bound: a measured slope of one
  covalent-modification step (the cascade's 4 to 5 is a system figure and no candidate for an edge's bound, whatever
  the number of its sources); the endocrine slope from a second cohort (Hoermann et al. already say it varies with
  state).

## 7. Limits of this record

- **Two passes.** Sections 1 to 3 are the first pass's; a reply of its was stopped by a safety classifier and it
  returned at once, as its brief required. Sections 4 to 8 and section 0 are the continuation's. Nothing of the
  first pass was lost: its log, record, script and pages were on disk.
- **Abstracts.** Every source is an abstract unless the works table says full text. Three full texts were read:
  Gutknecht et al. 2012 and Zhou and Danbolt 2013 (PubMed connector) and Herculano-Houzel 2009 (Europe PMC XML).
  Sentences that came inline through the connector and are not saved pages are in
  `SETTLE-FIXED_pages/pubmed_connector_inline_quotes.txt`, to be re-read against the sources by the check.
- **Not read, with the routes tried.** Fell 1992 (no abstract in PubMed or Europe PMC; PMC sent no full text);
  Heinrich and Rapoport 1974 (no abstract in Europe PMC); the full text of Jones et al. 1998 (Europe PMC 500 on
  seven requests at 19:52 to 19:57 UTC, which is a busy service and not a refusal; then the PubMed connector, which
  had no full text); the full text of Dreyfus et al. 2010 (first pass); the full text of Huang and Ferrell 1996, for
  a slope per tier of the cascade (12 December 2026, with the corrections: the PubMed connector answered "PMC sent
  no full text for PMC38339"; Europe PMC's `PMC38339/fullTextXML` timed out at 21:04 and 21:10 UTC and answered 500
  at 21:05 and 21:06 UTC, a busy service and not a refusal, to be requested again).
- **Corrections of 12 December 2026.** After the check of substance and the mechanical check (the `.check.md` and
  `.mech.md` files beside this record), six blocking findings were applied by a third pass on Fable 5.2
  (`claude-fable-5-2`): the attribution of a sentence in 5.2 (it is the encoder's comment, not the owner's words);
  the cascade's 4 to 5 moved from edge slopes to system slopes (6.1 to 6.4, section 0); a between-class reversal
  added and the sign part of A4 restated (5.1, 5.3, 5.4, section 0); the reach of the pH conclusion (1.4, 1.5,
  section 0); what a per-class share can be computed from (5.2, 5.4, cross-cutting finding 1); the within-type range
  of the resting potential and the superclass count (1.3, 2.3, 2.5, section 0). Each corrected passage is dated and
  says what it first read. The non-blocking findings of both checks were not applied by that pass. Its log is
  `settle_fixed_quantities_and_pools_2026-12-12.fix.progress.md`.
- **Single-source figures.** The 4 to 5 cascade steepness (a system slope over three tiers; one system, oocyte
  extracts); the endocrine slope (one
  cohort, and a second source says the gradient varies); the serotonin reversal across layer 5 projection classes;
  the receptor-reserve numbers (one tissue and receptor); each class share in section 4 that rests on one row.
- **Method flags under the uniform-method rule.** Microdialysis values are compared only within one transmitter
  (before against after, or genotype against genotype), never across transmitters. Hirschberg et al. 1995 is an
  oocyte value. Most measurements are in rat or mouse; the human ones are Abi-Dargham et al. 2000, Nishizawa et al.
  1997, Spencer et al. 1990, Hoermann et al. 2010 and the cell counts.
- **The graph.** No v5 graph exists. Counts are from scratch graph H (8 December 2026 build, counted 12 December
  2026) and are history for any later graph; H carries no per-class weights, so nothing about a class's weight at a
  given node was measured. The class list (19 pooled classes) is read from the code of this worktree.
- **Arithmetic.** Blocks F1 to F5 (`..._checks.py`) and F6 to F8 (`..._checks_rest.py`); every input is marked
  SOURCED, TEST, ASSUMPTION or CONDITIONAL in the scripts. The formula J'/J = 1 / (1 + C (1/f - 1)) is derived here
  for a linear chain and is not quoted from a source.
- **Two figures of the analysis are corrected by section 5.2, as a finding and not an edit of that record**: its
  series example (0.25 as the physiological value for two steps at 0.5, stated there under a premise marked for this
  pass) and its parallel example (0.8 for two routes at 0.4, which counts absolute capacities).
- **Not done here, by the Models rule.** Licence verification and `docs/references.bib` entries (Opus); the works
  table below is for them.

## 8. Works relied on

A is the first pass's folder `<scratchpad>/fable_queue_1212/SETTLE-FIXED_pages/`, B the continuation's
`<scratchpad>/fable_queue_1212/SETTLE-FIXED-REST_pages/`, C the check of substance's
`<scratchpad>/fable_queue_1212/CHECK-SETTLE-FIXED_pages/` (two works, added with the corrections of 12 December
2026); a 16-character name is the start of the saved page's
SHA-256 and of its file name (each has a `.json` beside it with address, time and full SHA-256; the first pass's
index is `SETTLE-FIXED_tools/epmc_manifest.tsv`). The last column is a mechanical index (surname followed by the
year), so a work cited without its year in a sentence can be missed. Works marked "not cited in the text" were read
and are not relied on.

| Work | Journal | PMID | PMCID | DOI | Copy read (A = `SETTLE-FIXED_pages/`, B = `SETTLE-FIXED-REST_pages/`, C = `CHECK-SETTLE-FIXED_pages/`) | Sections |
| --- | --- | --- | --- | --- | --- | --- |
| Abi-Dargham 2000 | Proc Natl Acad Sci U S A | 10884434 | PMC16677 | 10.1073/pnas.97.14.8104 | abstract; Europe PMC record, A:bcdc500e1b21efff | 1 |
| Attwell 2001 | J Cereb Blood Flow Metab | 11598490 |  | 10.1097/00004647-200110000-00001 | abstract; PubMed connector, inline, not saved (first pass, step 15) | 2 |
| Avesar 2012 | Front Neural Circuits | 22454619 | PMC3308333 | 10.3389/fncir.2012.00012 | abstract; Europe PMC record, A:6648e95f0510a168 | 5 |
| Baganz 2008 | Proc Natl Acad Sci U S A | 19033200 | PMC2596260 | 10.1073/pnas.0800466105 | abstract; Europe PMC record, B:56bd70994e75536b | 4 |
| Black 1983 | Proc R Soc Lond B Biol Sci | 6141562 |  | 10.1098/rspb.1983.0093 | abstract; Europe PMC record, B:56beb26363f2a5cc | 5 |
| Cantó 2015 | Cell Metab | 26118927 | PMC4487780 | 10.1016/j.cmet.2015.05.023 | abstract; Europe PMC record, A:c115553015b40ac4 | 3 |
| Chen 2000 | Science | 10915626 |  | 10.1126/science.289.5479.625 | abstract; Europe PMC record, A:50ed00de71610bb2; PubMed connector, A:batch1 | 3 |
| Chesler 2003 | Physiol Rev | 14506304 |  | 10.1152/physrev.00010.2003 | abstract; PubMed connector, A:batch2 | 1 |
| Colquhoun 1998 | Br J Pharmacol | 9846630 | PMC1565672 | 10.1038/sj.bjp.0702164 | abstract; PubMed connector, A:batch2 | not cited in the text |
| Danbolt 2001 | Prog Neurobiol | 11369436 |  | 10.1016/s0301-0082(00)00067-8 | abstract; PubMed connector, A:batch2 | not cited in the text |
| Daws 2009 | Pharmacol Ther | 19022290 | PMC2739988 | 10.1016/j.pharmthera.2008.10.004 | abstract; Europe PMC record, A:03d098ef11f075a5; PubMed connector, A:batch2 | 4 |
| Dreyfus 2010 | J Neurosci | 20053892 | PMC2880440 | 10.1523/jneurosci.4305-09.2010 | abstract; Europe PMC record, A:3c2bea93fdadee0a; PubMed connector, A:batch1 | 1, 2 |
| Du 2008 | Proc Natl Acad Sci U S A | 18443293 | PMC2359810 | 10.1073/pnas.0710766105 | abstract; Europe PMC record, A:6d4913cdd3d5447e; PubMed connector, A:batch2 | not cited in the text |
| Fell 1992 | Biochem J | 1530563 | PMC1132899 | 10.1042/bj2860313 | NOT READ: no abstract in either index, PMC sent no full text; Europe PMC record, A:3f05837bc92465b5; PubMed connector, A:batch2 | 5 |
| Fell 1995 | Biochem J | 7575476 | PMC1136115 | 10.1042/bj3110035 | abstract; Europe PMC record, B:42e8c3ba1def9965 | 5 |
| Férézou 2002 | J Neurosci | 12196560 | PMC6757992 | 10.1523/jneurosci.22-17-07389.2002 | abstract; Europe PMC record, C:66fd265cf0cef8f7 (read by the check of substance, re-read for the correction of 12 December 2026) | 5 |
| Fernstrom 1971 | Science | 5581909 |  | 10.1126/science.173.3992.149 | abstract; Europe PMC record, A:a65d453de09d3d0d; PubMed connector, A:batch1 | 3, 6 |
| Ferrell 2014 | Trends Biochem Sci | 25240485 | PMC4214216 | 10.1016/j.tibs.2014.08.003 | abstract; Europe PMC record, B:d4daa6456ebdc345 | 6 |
| Fritze 2017 | J Neurochem | 28653748 |  | 10.1111/jnc.14114 | abstract; Europe PMC record, A:9de74fb6c12a379b; PubMed connector, A:batch1 | 1 |
| Gerfen 1990 | Science | 2147780 |  | 10.1126/science.2147780 | abstract; Europe PMC record, A:dfeb1ab9c9b6009e; PubMed connector, A:batch2 | 5 |
| Goldbeter 1981 | Proc Natl Acad Sci U S A | 6947258 | PMC349147 | 10.1073/pnas.78.11.6840 | abstract; Europe PMC record, A:2c46241de0ba0caf; PubMed connector, A:batch2 | 6 |
| Gowans 2013 | Cell Metab | 24093679 | PMC3791399 | 10.1016/j.cmet.2013.08.019 | abstract; Europe PMC record, A:0b91c839695ba391; PubMed connector, A:batch1 | 3 |
| Gu 2017 | Science | 29123071 | PMC5747364 | 10.1126/science.aao3265 | abstract; Europe PMC record, A:136748272e0fae52; PubMed connector, A:batch1 | 3 |
| Gutknecht 2012 | PLoS One | 22912815 | PMC3422228 | 10.1371/journal.pone.0043157 | full text, PubMed connector (A:pubmed_connector_fulltext_PMC3422228.json); Europe PMC record, A:b4ad55e6db0f5403; PubMed connector, A:batch2 | 5, 6 |
| Hardie 2012 | Nat Rev Mol Cell Biol | 22436748 | PMC5726489 | 10.1038/nrm3311 | abstract; Europe PMC record, A:c72ba1e2c295f030; PubMed connector, A:batch1 | 3 |
| Harris 2012 | Neuron | 22958818 |  | 10.1016/j.neuron.2012.08.019 | abstract; PubMed connector, inline, not saved (first pass, step 15) | not cited in the text |
| Heiman 2008 | Cell | 19013281 | PMC2696821 | 10.1016/j.cell.2008.10.028 | abstract; Europe PMC record, B:122284e5340fb41b | 5 |
| Heinrich 1974 | Eur J Biochem | 4830198 |  | 10.1111/j.1432-1033.1974.tb03318.x | NOT READ: no abstract in Europe PMC; Europe PMC record, B:c73ba4ee0a46118e | 5 |
| Herculano-Houzel 2009 | Front Hum Neurosci | 19915731 | PMC2776484 | 10.3389/neuro.09.031.2009 | full text XML, Europe PMC (B:979b66a4c1177578); Europe PMC record, B:c7ab50639473cf8b | 4 |
| Hirschberg 1995 | J Gen Physiol | 8786350 | PMC2229305 | 10.1085/jgp.106.6.1053 | abstract; Europe PMC record, A:8a305c30444eaebe; PubMed connector, A:batch2 | 2, 6 |
| Hirsilä 2003 | J Biol Chem | 12788921 |  | 10.1074/jbc.m304982200 | abstract; Europe PMC record, A:654a7d46d681e149; PubMed connector, A:batch1 | 3, 6 |
| Hoermann 2010 | Eur J Endocrinol | 20299491 |  | 10.1530/eje-10-0106 | abstract; Europe PMC record, A:1724daa6b2a96c79 | 6 |
| Huang 1996 | Proc Natl Acad Sci U S A | 8816754 | PMC38339 | 10.1073/pnas.93.19.10078 | abstract; Europe PMC record, A:2a066b2cda4dab5c; PubMed connector, A:batch2 | 6 |
| Ingram 2002 | Nat Neurosci | 12352983 |  | 10.1038/nn920 | abstract; PubMed connector, A:batch1 | 2 |
| Jones 1998 | Proc Natl Acad Sci U S A | 9520487 | PMC19957 | 10.1073/pnas.95.7.4029 | abstract; Europe PMC record, A:e9fe788839ac4669; PubMed connector, A:batch2 | 1, 4, 6 |
| Kacser 1981 | Genetics | 7297851 | PMC1214416 | 10.1093/genetics/97.3-4.639 | abstract; Europe PMC record, A:393acae6914f8d59; PubMed connector, A:batch2 | 5, 6 |
| Kay 2017 | Front Cell Dev Biol | 28534026 | PMC5420573 | 10.3389/fcell.2017.00041 | abstract; PubMed connector, A:batch2 | 2 |
| Kazmi 2013 | Drug Metab Dispos | 23378628 | PMC3608459 | 10.1124/dmd.112.050054 | abstract; Europe PMC record, A:6878c3d4e261a33e | 1 |
| Kersanté 2013 | J Physiol | 23381899 | PMC3678035 | 10.1113/jphysiol.2012.246298 | abstract; Europe PMC record, B:a12e19b257fc4b6d | 4 |
| Kuo 1994 | Mol Pharmacol | 7969051 |  | 10.1016/s0026-895x(25)09804-9 | abstract; Europe PMC record, A:718ef5da3ef3ebeb | 1 |
| Kuo 1997 | Mol Pharmacol | 9187275 |  | 10.1124/mol.51.6.1077 | abstract; Europe PMC record, A:1f9683dd410d804e | 1, 2 |
| Kuo 1997 | Br J Pharmacol | 9249262 | PMC1564785 | 10.1038/sj.bjp.0701221 | abstract; Europe PMC record, A:bbc072821bf8c84a | 1, 2 |
| Larsen 2014 | Glia | 24482245 | PMC4302754 | 10.1002/glia.22629 | abstract; Europe PMC record, A:0bd81ddc61ffe3b7 | 3, 4 |
| Laruelle 2000 | J Cereb Blood Flow Metab | 10724107 |  | 10.1097/00004647-200003000-00001 | abstract; Europe PMC record, A:74b9ba3e3da82119 | 1 |
| Leniger 2002 | Epilepsia | 12027906 |  | 10.1046/j.1528-1157.2002.32601.x | abstract; Europe PMC record, A:0791c0b4faf6702d | 1 |
| Leniger 2004 | Br J Pharmacol | 15197104 | PMC1575064 | 10.1038/sj.bjp.0705850 | abstract; Europe PMC record, A:6c49d396fed31f4f | 1 |
| Mathews 2004 | J Neurosci Methods | 15589347 |  | 10.1016/j.jneumeth.2004.05.017 | abstract; Europe PMC record, B:5d2260c656a954ce | 4, 5, 6 |
| McKinney 2005 | J Neurochem | 15663479 |  | 10.1111/j.1471-4159.2004.02850.x | abstract; Europe PMC record, A:69576ed1e3cb711f; PubMed connector, A:batch1 | not cited in the text |
| Meller 1987 | Mol Pharmacol | 2885734 |  | 10.1016/s0026-895x(25)10474-4 | abstract; Europe PMC record, A:fc880f1c983dbf17 | 2, 5 |
| Mirza 2009 | Br J Clin Pharmacol | 19916989 | PMC2791971 | 10.1111/j.1365-2125.2009.03521.x | abstract; Europe PMC record, A:88cd05e4eceb62e5; PubMed connector, A:batch1 | 1 |
| Moghaddam 1990 | J Neurochem | 1969939 |  | 10.1111/j.1471-4159.1990.tb01230.x | abstract; Europe PMC record, A:80081a75328677f7; PubMed connector, A:batch1 | 1 |
| Morón 2002 | J Neurosci | 11784783 | PMC6758674 | 10.1523/jneurosci.22-02-00389.2002 | abstract; Europe PMC record, A:0a86cac96bedf619; PubMed connector, A:batch1 | 4 |
| Nichols 2006 | Nature | 16554807 |  | 10.1038/nature04711 | abstract; Europe PMC record, A:d65eacde330df361; PubMed connector, A:batch1 | 3 |
| Nishizawa 1997 | Proc Natl Acad Sci U S A | 9144233 | PMC24674 | 10.1073/pnas.94.10.5308 | abstract; Europe PMC record, A:65fd4bc2e489e6c5 | 3 |
| Ohkuma 1978 | Proc Natl Acad Sci U S A | 28524 | PMC392768 | 10.1073/pnas.75.7.3327 | abstract; Europe PMC record, A:34b637a17f50c414; PubMed connector, A:batch2 | 1 |
| Perez-Reyes 2003 | Physiol Rev | 12506128 |  | 10.1152/physrev.00018.2002 | abstract holds no number; not relied on; Europe PMC record, A:9ee6777eba2cd9d2 | not cited in the text |
| Petr 2015 | J Neurosci | 25834045 | PMC4380995 | 10.1523/jneurosci.4255-14.2015 | abstract; Europe PMC record, A:da059a3e109725d6; PubMed connector, A:batch1 | 4, 5 |
| Pissadaki 2013 | Front Comput Neurosci | 23515615 | PMC3600574 | 10.3389/fncom.2013.00013 | returned by a query of the first pass; not used; Europe PMC record, A:10cd5f76c893ee17 | not cited in the text |
| Puig 2011 | Mol Neurobiol | 22076606 | PMC3282112 | 10.1007/s12035-011-8214-0 | abstract; Europe PMC record, C:5be5cd300454d27f (read by the check of substance, re-read for the correction of 12 December 2026) | 5 |
| Rivera 1999 | Nature | 9930699 |  | 10.1038/16697 | abstract; Europe PMC record, A:fa03c1f5d17bc428; PubMed connector, A:batch2 | 2, 5 |
| Schwanhäusser 2011 | Nature | 21593866 |  | 10.1038/nature10098 | abstract; Europe PMC record, B:4f533cb2c937a98c | 5 |
| Schwanhäusser 2013 | Nature | 23407496 |  | 10.1038/nature11848 | corrigendum returned by the first title query; not used; Europe PMC record, B:c4243366256b060d | not cited in the text |
| Sibson 1998 | Proc Natl Acad Sci U S A | 9419373 | PMC18211 | 10.1073/pnas.95.1.316 | abstract; Europe PMC record, B:d9b0ab456bb421fe | 4 |
| Spencer 1990 | J Clin Endocrinol Metab | 2105333 |  | 10.1210/jcem-70-2-453 | abstract; Europe PMC record, B:ce03997563dcb8dc | 6 |
| Surmeier 2007 | Trends Neurosci | 17408758 |  | 10.1016/j.tins.2007.03.008 | abstract; Europe PMC record, A:e32b48004b96d58e; PubMed connector, A:batch2 | 5 |
| Tanaka 1997 | Science | 9180080 |  | 10.1126/science.276.5319.1699 | abstract; Europe PMC record, A:ddf33cf9df207808; PubMed connector, A:batch1 | 5 |
| Tripathy 2015 | J Neurophysiol | 25810482 | PMC4455486 | 10.1152/jn.00237.2015 | abstract; PubMed connector, A:batch1 | 2 |
| Wilson 1996 | J Neurosci | 8601819 | PMC6578540 | 10.1523/JNEUROSCI.16-07-02397.1996 | abstract; PubMed connector, A:batch1 | 1, 2 |
| Xia 1998 | Nature | 9774106 |  | 10.1038/26758 | abstract; Europe PMC record, A:30c22ef6db79bfcc; PubMed connector, A:batch2 | not cited in the text |
| Yavich 2007 | J Neurosci | 17881525 | PMC6672678 | 10.1523/jneurosci.0665-07.2007 | abstract; Europe PMC record, A:e59ff2e4ecbaf4f5; PubMed connector, A:batch1 | 4 |
| Yu 2006 | Nat Neurosci | 16921370 |  | 10.1038/nn1754 | abstract; Europe PMC record, A:ac3ee8cfea715618; PubMed connector, A:batch2 | 5, 6 |
| Zerangue 1996 | Nature | 8857541 |  | 10.1038/383634a0 | abstract; PubMed connector, A:batch1 | 2 |
| Zhou 2013 | Front Endocrinol (Lausanne) | 24273530 | PMC3822327 | 10.3389/fendo.2013.00165 | full text, PubMed connector, inline; sentences in A:pubmed_connector_inline_quotes.txt; Europe PMC record, A:adc11d80b3d640a4; PubMed connector, A:batch2 | 2, 4, 5, 6 |

**Cited through the repository's own records, not read in either pass.** Düsterwald et al. 2018 (the constants of
`membrane_potential.py`; decision 9.112); Qiao et al. 2014 and Chemin et al. 2002 (rows of
`docs/records/2026-11/item37e_pass_check_2026-11-28.md`); Jones and Keep 1987 and Ransom et al. 2000
(`docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md`); the Hill-coefficient sources of the 37e
check's rows 1 to 8, 37 and 38. **Cited through a source read.** Azevedo et al. 2009, through Herculano-Houzel 2009.
**PubMed attribution.** Records and full texts marked "PubMed connector" were retrieved from PubMed and PubMed
Central; the DOI of each is in the table (https://doi.org/ followed by the DOI).
