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

(Written last; see the end of each section until this is filled.)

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
item 37 is built". What physiology gives is the spread between classes at rest, which is as large as any plausible
perturbation: striatal spiny neurons' Down state "varied among neurons from -61 to -94 mV" (Wilson and Kawaguchi
1996, abstract), against the one generic neuron's -72.6 mV (see 2.3).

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
  abstract). Two medications, two papers, one laboratory.
- *Extracellular fluid and plasma.* Topiramate "can cause metabolic acidosis in some patients", by impairing renal
  bicarbonate reabsorption and proton excretion through carbonic anhydrase inhibition (Mirza et al. 2009, review,
  abstract). The size in brain interstitial fluid was not read.
- *Lysosomes.* Resting lysosomal pH "seems to be 4.7-4.8", and "Exposure of the cells to various weak bases ... causes
  the pH to increase" (Ohkuma and Poole 1978, abstract; macrophages). Lipophilic amines with pKa above 6
  "can accumulate in lysosomes", which "contributes to the large volume of distribution characteristic of numerous
  cardiovascular and central nervous system [medications]" (the bracket replaces one word); agents that collapse the
  lysosomal pH gradient cut the cellular partitioning of propranolol and imipramine "by at least 40%" (Kazmi et al.
  2013, abstract; hepatocyte line). So the many study medications that are lipophilic amines both depend on and
  perturb lysosomal pH; how far therapeutic exposure raises it in neurons was not read.
- *In general.* Brain pH is regulated by Na+/H+ exchange, Na+-driven and passive Cl-/HCO3- exchange and Na+-HCO3-
  cotransport, with differences "among the functionally and morphologically diverse neurons and glial cells", and
  electrical activity itself shifts intracellular and extracellular pH (Chesler 2003, review, abstract).

**Inferred (block F4).** A fall of 0.18 in cytosolic pH lowers the neutral fraction of a base of pKa 8.0 or 9.5 by
31% to 34% (a base's neutral fraction is nearly proportional to 10^(pH - pKa) when pKa is well above pH), and the
lysosome-to-cytosol ratio of a monobasic amine from about 243 to 169 (pKa 8.0); a rise of 0.5 in lysosomal pH lowers
that ratio from 243 to 77. So where the compartment's pH moves, a compound's ion state and its trapped share, which
37j fixes at resting pH, move by tens of percent, and for a lysosomotropic amine the compound moves the very pH its
own distribution is computed from.

**What it implies.** *Confirmed for three compartments, narrow in reach.* The perturbations that move pH by a
measured amount are the carbonic anhydrase inhibitors among the study's medications (cytosol about -0.18;
extracellular through systemic acidosis) and the lipophilic amines (lysosome, direction up, size not read). For
compounds outside those two groups nothing read here moves a compartment's pH, so 37j's resting-pH reading stands for
them. In graph terms: the proton node of the cytosol (`MAM02039c`), of the extracellular space (`MAM02039e`) and of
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
  node of the compartment. (ii) is closer for those two groups and changes nothing for the rest.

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
- Across the literature, neuron types "cluster by biophysical properties into six to nine superclasses" once
  recording conditions are accounted for (Tripathy et al. 2015, abstract).
- Thalamic neurons have a T-type window current that contributes to their resting potential (Dreyfus et al. 2010,
  abstract); the repository holds its conductance as about 1.7 uS/cm2, "which would weigh about 3.3 mV, more than the
  whole chloride term, against the 0.012 mV this build gives every cell class" (`membrane_potential.py`, decision
  9.113).
- The chloride reversal potential is set by the balance of chloride loaders and extruders, which differs by cell
  class and age: KCC2's induction turns GABA_A responses "from depolarizing to hyperpolarizing", and reducing KCC2
  "produces a marked positive shift in the reversal potential of GABAA responses" (Rivera et al. 1999, abstract).

**Inferred.** The generic neuron's -72.6 mV and its conductance shares (K+ 0.636, Na+ and Cl- 0.182 each) are one
point in a range that spans at least -61 to -94 mV between and within classes. Three consequences for the graph: the
weight of every conductance edge, g_i |E_i - V_rest| / g_total, changes with the class's V_rest and g_total (a K+
pore's driving force is 22.5 mV at -72.6 mV and about 10 mV at -85 mV); the openable shares of 1.3 change with it
(a T-type population is about half available at -72.6 mV and, on 1.3's curves, mostly available at -85 mV); and the
sign of a chloride conductance edge, sign(E_Cl - V_rest), can differ between classes.

**What it implies.** *Confirmed; the size is of the order of the row's own terms.* Per-class constants are not
sourced as a table by anything read here; the superclass result says six to nine sets of constants would cover the
measured diversity, which is fewer than the model's cell classes.

**Not settled.** A per-class table of V_rest, input conductance and E_Cl for the model's classes (a sourcing pass of
its own, under the uniform-method rule: one preparation and one junction-potential convention across classes, as 37e
did for the gating curves); what to do with classes that fire spontaneously and have no resting potential (A9's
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
  V_rest, g_total and E_Cl for six to nine biophysical superclasses and assign the model's classes to them. (iii)
  Let the per-pore conductances be learned inside sourced bounds where 9.170's criterion admits them, which the owner
  already named as that rule's first case. (ii) and (iii) are compatible: (ii) supplies the bounds (iii) needs.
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
3. **The share is already half-present in the graph.** A reaction's class weight says which classes run it (EAAT2's
   reaction carries a high weight in `astrocyte`). What the weight lacks is the class's size: relative expression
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
