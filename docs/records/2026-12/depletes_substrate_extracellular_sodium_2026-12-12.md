Model self-report: claude-fable-5-2 (Fable 5.2)

# The derived depletion edge and the extracellular sodium pool (pass DEPL, 12 December 2026)

Prepared for the owner of perturbation-symptom-modules. Queued by the owner on 8 December 2026 ("yes queue it for
Fable"). This record proposes and does not rule. Nothing but this record, its progress log
(`depletes_substrate_extracellular_sodium_2026-12-12.progress.md`) and the pass folder of saved pages was written;
no code, config, decision row, registration text or study-sheet content was changed.

The question. The linear-response encoder builds a derived relation, `depletes_substrate`. Through it one sodium pore's
flux lowers the extracellular sodium pool (`NEURON_MAM02519e`), and the pool, being a substrate of every other sodium
pore, lowers their flux. Under option (b) of item 37a (Nax takes a conductance edge) this route is present for every
sodium pore that has a conductance edge. Does that match physiology?

Graphs named in this record. **H** is the Opus pass's scratch build, a hybrid at head `4c764622` built on 8 December
2026 (`<scratchpad>/nax_edge_challenge_1208/chk_H`, 36,896 nodes, 261,059 stored edges, option (c) for Nax, no gene and
protein split); it is not a release and no release carries item 37's `pores_and_clamped_pools` build yet. **F** is that
pass's small fixture. Every count below is from H and was taken on 12 December 2026 unless it says otherwise. Under
option (b) (worktree `agent-abd4b2171043eaba3`, head `2605bdda`) the one difference on these routes is that
`MAR_NAX_SODIUM` also carries a conductance edge into `VM_c`.

## 1. What the edge is, read from the code

Read-only, in the worktree `fable-queue-1212` at `7b93828f`.

**How it is derived** (`mechanistic_pathway_learning/models/linear_response_encoder.py`, `expanded_adjacency_entries`,
lines 1264-1275). For every stored `substrate_of` edge, metabolite -> reaction, that is not a carrier edge, the encoder
appends one entry in the other direction, reaction -> metabolite, under its own relation `depletes_substrate`, with

- **sign -1** (`signs.append(-torch.ones(...))`),
- **weight equal to the substrate edge's weight** (`weights.append(weights_of_edges[forward_edges])`). The registration
  says the same: "A derived relation inherits its parent edge's weight, each being the same physical edge read in the
  other direction" (`docs/preregistration.md`, item 32c, lines 2256-2257), and "a **derived** relation keeps demand 1,
  because `depletes_substrate` and `product_opposes` are built by the encoder from `substrate_of` and `product_of` and
  have no coefficient of their own in the edge table" (item 32b, line 2240).

Entries that leave a non-propagating (currency) node are dropped; entries that enter one are kept and go nowhere. The
same block is in the option (b) worktree (its line 1054).

**What the value is.** The substrate edges of the pool carry weight 1 (H: all 28). The value the encoder uses is the
share `sign * w / sum(w entering the destination)`. On H the extracellular sodium pool receives 338 `changes_ion_pool`
edges (321 of sign -1, 17 of +1; Human-GEM transport reactions), 1 `product_of` edge and 28 derived depletion entries,
so under `total_in_degree` each depletion entry arrives at **-1/367 = -0.0027** before the relation's learned gain
(bounded by the 0.9 contraction). Under the registered `forward_cone` normalisation (`configs/registered_rules.json`)
the divisor counts only the entering edges whose source the seed reaches, so for a perturbation that reaches a single
sodium pore the entry can arrive at up to -1. The relation has one learned gain per propagation channel, shared by all
`depletes_substrate` entries of the graph (13,710 on the synthetic graph of the root-finder measurement; the count on
the current real graph was not taken).

**Which quantity it stands for.** The module docstring (lines 54-56): "The stoichiometric reading needs edges the graph
does not store: a reaction's flux change depletes its substrates, so every substrate_of edge (metabolite -> reaction)
gets a reverse edge reaction -> metabolite with sign -1 under its own relation, depletes_substrate." So the entry stands
for mass balance at a metabolite pool in a closed system: more flux through a consumer lowers the pool, and the lowered
pool lowers every other consumer by mass action (`substrate_of`, +1). It carries no magnitude of its own: it does not
know how large the pool is, how fast the pool is refilled, or how much one consumer takes relative to the pool's
turnover. The one place the encoder already withholds it is carriers, on exactly that ground (lines 43-45): "carriers
get no depletion edge. A carrier pool is recycled (tetrahydrobiopterin used by PAH is regenerated through PCBD1 and
QDPR), so one consumer slowing down barely moves the pool".

**The route in question.** On H the extracellular sodium pool is a substrate of 28 reactions: 16 with a conductance edge
into `VM_c` (`MAR_SODIUM_LEAK`, `RCT_2730664` NALCN, `RCT_3295580` TRPM4/5, three AMPA and one kainate reaction,
`RCT_622325` nicotinic, two 5-HT3, `RCT_2671885` ASIC, `RCT_2672334` SCNN, `MAR_ENAC_SODIUM`, `MAR_NAV_SODIUM`,
`MAR_HCN_CURRENT`, `MAR_P2X_CATION_ENTRY`), `MAR_NAX_SODIUM` (a 17th with a conductance edge under option (b)), and 11
transporters (the SLC6 monoamine, GABA and choline carriers, SLC1 glutamate uptake, SLC38 glutamine, NKCC, NCC, two
Na+/H+ exchangers). Each of the 28 depletes the pool; the pool feeds each of the 28. So a gain at any one sodium pore
lowers the drive of every other sodium pore and transporter, and through the 16 (or 17) conductance edges that lowering
reaches `VM_c` with a negative sign. The Opus trace measured its size (`trace.md` T1, checked in `trace.check.md`): on H
the 16 four-edge paths from SCN7A through the pool sum to -2.08e-4 in normalised product against -2.5e-6 for the
cytosolic pool route, 99 per cent of the first-order paths' product (93 per cent on F), and the carrier mask of
`--carrier-rule all` does not remove them. The pool's own edge into `VM_c` is absent: under `pores_and_clamped_pools`
the three extracellular pools take weight 0 (`membrane_potential.clamped_pool_edge_weights`; decision 9.112).

**An inconsistency inside the build, stated as structure.** Item 37 already treats the extracellular pools as clamped at
steady state: `docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md`, section 7, recommended "Set all
three extracellular weights to 0", on the ground that "every source that gives the extracellular space its
physiological exchange route gives 0", and named the gap that "for Na+_o and Cl-_o the 0 rests on the
blood-brain-barrier route that the models omit and the anchors document only for K+". The clamp closed the pool's
direct edge into `VM_c`. It did not close the pool's `substrate_of` edges, so the same pool that is clamped for the
Nernst route still moves, by the depletion entries, for the mass-action route. D1 and D2 below are the evidence on that
gap; D3 is what follows for the route.

## 2. D1. How much sodium influx through pores changes extracellular [Na+]

Every quotation below was read on 12 December 2026 in the copy named in section 6. "Abstract" means only the abstract
was read.

### 2.1 Bulk interstitial fluid, measured

| Condition | Change in [Na+]o | Change in [K+]o, same source | Source |
|---|---|---|---|
| Repetitive stimulation and self-sustained afterdischarges, cat sensorimotor cortex in vivo, ion-selective microelectrodes | "In all cortical layers [Na+]o initially decreased by 4-7 mM. In depths of more than 600 micrometer below the cortical surface such decreases usually turned into increases of 2-6 mM during the course of the SADs" | No figure in this abstract: [Na+]o reached its maximum "at times when [K+]o was still elevated above the baseline concentration". For the size of the K+ rise see the next row (seizures, several laboratories) and the Hansen and Zeuthen row (another condition). The extracellular space shrank: "30% reduction at 1,000 micrometers; Dietzel et al. 1980", as this abstract cites the laboratory's earlier measurement | Dietzel, Heinemann, Hofmeier and Lux 1982 (abstract) |
| The same data, as a later review reads them | "epileptiform activity is associated with a peak reduction in [Na+]e of approximately 4-7 mM (a typical resting [Na+]e is 145 mM ...; Dietzel et al., 1982)", measured "without volume correction"; "Without this volume contraction and its 'concentrating effect', the reduction in [Na+]e would be expected to be greater" | "in vivo seizures and in vitro seizure-like activity both result in dynamic increases in [K+]e, reaching peak levels of between 9 and 12 mM", for which it cites five works (Pumain et al.; Yaari et al.; Avoli et al.; Dreier and Heinemann; Gnatkovsky et al.), none of them read here | Raimondo et al. 2015 (full text). For Na+ not independent of the row above: it cites it. For K+ it is the independent source of known peer review this record uses |
| Isoflurane at "concentrations clinically relevant for burst suppression anesthesia" (the abstract gives no percentage), rat cortical slices, ion-selective microelectrodes. In a separate enzyme assay of the same study Na+/K+-ATPase activity was "markedly reduced after isoflurane exposure (greater than 25%)"; the abstract does not attribute the Na+ change to it, and does not say how long the change lasted | "lowered extracellular sodium (153.4 +- 0.8 vs. 145.2 +- 6.0 mM; P < 0.001; n = 28)" | "increased baseline extracellular potassium (mean +- SD, 3.0 +- 0.0 vs. 3.9 +- 0.5 mM; P < 0.001; n = 39)" | Reiffurth et al. 2023 (abstract). Independent of the rows above |
| Spreading depression and ischaemia, rat cortex in vivo | first "only small changes of the other ion concentrations" while K+ rises to about 10 mM; then "[Na+]e rapidly decreased to 60 mM" | "from 3 to approximately 10 mM", then "to 55 mM" | Hansen and Zeuthen 1981 (abstract) |
| Normal function | "In normally functioning brain tissue, the fluctuations in ion levels are limited, but intense neuronal excitation causes [K+]o to rise and [Na+]o, [Ca2+]o to fall" | | Somjen 2002 (review, abstract) |

So, measured: in the two independent microelectrode measurements outside terminal depolarisation, [Na+]o moves by
4 to 8 mM, which is **3 to 5 per cent** of a resting 145 to 153 mM. It collapses (to 60 mM, a 60 per cent fall) only
in spreading depression and ischaemia, which are not steady states of working tissue: in spreading depression "the
ionic perturbations were spontaneously reverted" (Hansen and Zeuthen), and ischaemia is pump failure.

**At rest**, no source read reports a standing depletion of interstitial Na+ by resting pore flux, and none would be
expected to: the measured resting values are the bath or the cerebrospinal fluid's (153.4 +- 0.8 mM in Reiffurth's
control slices, which this pass takes to be the bath's value, the abstract not saying so; human CSF 147 (146-149)
mmol/l in 42 participants against serum 140 (138-141) in the 28 of them with a serum sample, median and interquartile
range, Table 1 of Lyckenvik et al. 2025, full text). The one lasting fall reported, under isoflurane, is taken up in
section 3, point 1. The review of
state-dependent interstitial ions (Rasmussen et al. 2020, full text) names K+, Ca2+, Mg2+ and H+ as the ions that
change with sleep, waking and locomotion, and holds no sentence reporting such a change for Na+ (searched in the saved
full text; an absence in one review, not a measurement of constancy).

### 2.2 The comparison with K+

Measured, from the rows above: in seizures and afterdischarges the two ions move in opposite directions by amounts of
the same order, a few millimoles per litre. The Na+ fall is 4 to 7 mM (Dietzel et al. 1982, cat cortex); the K+ rise is
to peaks of 9 to 12 mM (Raimondo et al. 2015, reviewing several laboratories), and from 3 to about 10 mM in the first
phase of spreading depression and ischaemia (Hansen and Zeuthen 1981, rat cortex, another condition). Because the
resting concentrations differ about fortyfold (145 against 3 to 3.5 mM), a change of that size is a 3 to 5 per cent
change of Na+ and about a threefold change of K+ (9 to 12 mM against a resting 3 to 3.5).

What is not established is that the two changes are equal and opposite, the neuron exchanging Na+ for K+ one for one.
That like-for-like statement was read only in the same laboratory's own summary of its cat afterdischarge experiments
("decreases in the Na+ concentration of similar magnitude", beside a K+ ceiling of 10 mM; Dietzel and Heinemann 1986,
abstract, a proceedings volume whose review is not stated where read), so it is reported here and not asserted: no
independent source read repeats it, and the two other measurements in the table do not show it (Hansen and Zeuthen:
K+ up by about 7 mM with "only small changes of the other ion concentrations"; Reiffurth et al.: Na+ down 8.2 mM
against K+ up 0.9 mM). The paragraph above and the arithmetic below do not need it.

Inferred by this pass (arithmetic on those numbers, RT/F = 26.7 mV at 37 degrees Celsius, cytosolic side held): a fall
of [Na+]o from 145 to 138 mM moves E_Na by 26.7 x ln(138/145) = **-1.3 mV**, against a driving force on Na+ of about 135
mV at rest (the build's E_Na +62.5 mV and V_rest -72.6 mV), so the Nernst effect on a sodium pore's current is about 1
per cent, and the mass-action effect the graph's `substrate_of` edge stands for is at most the 5 per cent itself. A rise
of [K+]o from 3 to 10 mM moves E_K by 26.7 x ln(10/3) = **+32 mV**. That is why extracellular K+ is the pool whose
activity-dependent change matters, and extracellular Na+ is not. (Isoflurane row: Na+ -5.3 per cent, K+ +30 per cent.)

### 2.3 Restricted spaces

- **Synaptic cleft: predicted, not measured.** Attwell and Iles 1979 (abstract), from published currents: "At the cat
  Ia synapse, the synaptic current is predicted to deplete a significant fraction of the available extracellular sodium
  ions"; at the frog endplate "the effects of sodium depletion and potassium accumulation on the reversal potential
  almost cancel". Jaeger and Tveito 2026 (full text; a Poisson-Nernst-Planck model of a glutamatergic cleft with AMPA
  receptors, bath Na+ set to 100 mM): "this results in a local Na+ depletion in the center of the synaptic cleft", more
  pronounced "as the number of AMPA receptors is increased"; the size of the depletion is in their figures, which this
  pass did not read; the consequence for the current they state is a comparison of two models ("the peak current
  computed using the PNP model is approximately 5% more negative than in the D model"), not the effect of the depletion
  itself. Both are models. **No source read measures Na+ in a synaptic cleft**, and Raimondo et al. give the reason for
  the bulk case too: "the high baseline extracellular concentration of Na+ ... reduces the signal to noise".
- What these models describe, if right, is a depletion that lasts as long as the synaptic current (milliseconds), is
  private to the receptors of that one cleft, and refills by diffusion from the surrounding space. It is the pore
  limiting itself. It is not one pore lowering a pool that the Nav channels of the axon, the leak channels of the soma
  and the transporters of other cells all draw on, which is what one shared node `NEURON_MAM02519e` says.
- **Perisynaptic and perivascular spaces: no source found.** The one perisynaptic model the search returned (Breslin
  et al. 2018) concerns cations retained inside thin astrocyte processes and holds perisynaptic extracellular Na+ at
  0.145 M as a parameter (read only in the excerpt the Consensus search returned, not in a saved copy, so nothing rests on it). No measurement of Na+ in a perivascular space was found; the second source tried for
  restricted spaces was the Consensus index after PubMed returned nothing for the cleft query. This is unsettled, not
  absent: only two indexes were searched.

### 2.4 Two bounds, derived here (inference, with the arithmetic written out)

(a) *Standing gradient between where Na+ enters and where the pump returns it.* The build's resting Na+ leak current is
2.70 uA/cm2, a flux J = 2.70e-6 / 96485 = 2.80e-11 mol cm-2 s-1. Let the two membranes facing an interstitial gap of
width w = 20 nm both take Na+ up over a length L, with the pumps that return it a distance L away. One-dimensional
diffusion along the gap gives a concentration difference of about J L^2 / (w D). With D = 1.33e-5 cm2/s (the free
diffusion coefficient of Na+ in water, a textbook constant not read from a source in this pass) and L = 1 um: 2.80e-11 x
1e-8 / (2e-6 x 1.33e-5) = 1.05e-8 mol/cm3 = **0.01 mM**, seven parts in 100,000 of 145 mM; with L = 10 um, 1 mM (0.7 per
cent). So at rest, and at ten times the resting flux, a sustained pore flux does not hold interstitial Na+ down locally.

(b) *One-off redistribution if the tissue were a closed compartment.* A sustained extra Na+ current raises cytosolic Na+
until the pump matches it (the build's S_Na = 0.0995 per uA/cm2). If every cell of the tissue doubled its resting Na+
conductance (+2.70 uA/cm2), [Na+]i would go from 14 to 14 x exp(0.269) = 18.3 mM; with cells four times the
extracellular volume (volume fraction about 0.2, as the 7 November record quotes Nicholson and Sykova) and no exchange
with anything, the 4.3 mM gained by cells would cost the interstitium 17 mM, about 12 per cent; the 7 November record's
models give 0.03 to 0.9 of the cytosolic sensitivity for the same closed case. That would lower E_Na by about 3 to 6
mV and V by 0.5 to 1.2 mV (times g_Na/g_total = 0.18), against some 20 mV of direct depolarisation by the doubled
conductance: **2 to 5 per cent of the direct effect, as an upper bound**, for a perturbation of every cell at once, and
only until the interstitium exchanges with blood and cerebrospinal fluid (D2).

## 3. D2. At the model's steady state, is extracellular Na+ held, or does it follow pore flux?

**The timescale the model reads.** The registration: "It goes to a fixed point to simulate steady state", with "The
perturbation is held on at every round" (item 7); a gene or allele perturbation "is lifelong and has no ramp: it is read
at its full level alone", and for a medication "The network is taken to settle quickly compared with how fast a
[medication's] exposure changes" (item 40, where the bracket replaces one word of the original); decision 9.157 solves
that state with a root-finder from rest. So the state read is the one that holds after hours to a lifetime of a
sustained perturbation, not the seconds after it starts.

**It is held. Two things hold it, in the order they act (points 1 and 2); point 3 records what the sources do and do
not say about the level it is held at.**

1. **The pump returns what the pores take (derivation; no source needed for the balance, sources for its speed).** At a
   steady state each cell's Na+ content is constant, so the cell's net Na+ flux is zero: what enters through pores and
   carriers leaves through the Na+/K+-ATPase and the exchangers, back into the same interstitial fluid. A sustained
   rise in one pore's flux is therefore not a sustained sink on the extracellular pool; it is a faster cycle through
   the cytosolic pool, whose level rises until the pump matches it. That rise is what the build's cytosolic edge
   already carries (S_Na = 0.0995, `membrane_potential.py:81-88`). The record of 7 November 2026 states the same
   algebra ("at steady state the neuron delivers no net flux to the extracellular space").

   *One measurement this balance has to accommodate, and which does not support it.* Reiffurth et al. 2023 (abstract)
   report extracellular Na+ lower by 8.2 mM (5 per cent) under isoflurane in cortical slices (2.1). The abstract gives
   the Na+ fall and the reduced Na+/K+-ATPase activity as separate results and does not attribute the one to the other;
   its computational model "reproduced the observed effects on extracellular potassium", with no mention of sodium; and
   it does not say how long the fall lasted. By the balance above a cell at steady state delivers no net flux to the
   interstitium whether its pump is weak or strong, and a slice is perfused from a bath (taken here to be the 153.4 mM
   of the control value). A fall that lasts beside that reservoir is therefore one of three things, between which the
   abstract does not let this pass choose: not a steady state (cells still gaining Na+ over the time of the recording);
   a change of extracellular volume or water; or a standing gradient between the bath and the recording depth, over
   the hundreds of micrometres of a slice and not the 1 to 10 um of bound (a) in 2.4, which itself needs a continuing
   net uptake by cells and so is the first case seen in space. It is the one lasting fall of [Na+]o beside an open
   reservoir found in this pass, it is 5 per cent, and its cause is open here; the full text was not read.
2. **Exchange with blood and cerebrospinal fluid refills the one-off redistribution within hours (measured rate,
   inferred consequence).** Hladky and Barrand 2016 (full text), reviewing the tracer work: "Cserr et al. measured the
   rate of Na+ efflux after injecting 22Na+ into the parenchyma of rats, and found a rate constant of 0.43 h-1"; Davson
   and Welch's influx gives "a PS product ... of 0.074 cm3 h-1 g-1 for Na+ influx", and the efflux estimate "0.43 h-1 x
   0.16 cm3 g-1 = 0.069 cm3 h-1 g-1, is within the range of the estimates based on tracer influx"; "At the blood-brain
   barrier Na+ tracer influx into the brain substantially exceeds any possible net flux" (abstract); "The blood-brain
   barrier also plays the principal role in long-term regulation of the ionic composition of ISF". The primary
   measurement behind the influx side, read as an abstract: cerebrovascular permeability "1.4 X 10(-7) for 22Na"
   against "13.5 X 10(-7) for 42K" cm s-1 (Smith and Rapoport 1986, rat). The inference: a rate constant of 0.43 per
   hour is a time constant of 2.3 hours, so a deficit of interstitial Na+ left by cells that have taken Na+ up is made
   good from plasma within a few hours, far inside the timescale the model reads. The reservoir behind the barrier is
   the body's extracellular fluid, whose Na+ content is hundreds of times what brain cells could take up (bound (b) of
   2.4 moves about 4 mmol per litre of cells; this ratio is this pass's arithmetic with textbook body-fluid volumes, not
   a sourced number).
3. **The level it is held at: in cerebrospinal fluid, a narrow band that moves with body water; the interstitial
   concentration is measured by none of the sources read, and what sets the level is not settled by them (measurements
   listed by compartment, no conclusion drawn).**
   - *Cerebrospinal fluid and serum; people, one sample each.* "CSF ion concentrations were highly stable and
     maintained within distinct, narrow ranges": CSF Na+ 147 (146-149) mmol/l (n = 42) against serum 140 (138-141)
     (n = 28, the participants with both fluids), a ratio of 1.05. "Na+ and Ca2+ displayed moderate associations
     with serum levels" where K+, Cl- and Mg2+ showed none, but the Na+ correlation was "significant only before
     adjusting for multiple comparisons", and the
     authors conclude against dependence on serum: "CSF ion concentrations are precisely regulated, largely independent
     of serum levels". They question whether the Na+ and Ca2+ correlations "represents a direct ionic equilibrium with
     serum", suggest they "may rather reflect a lesser control of these ions within the CNS, resulting in higher
     susceptibility to dilution when serum hydration transfers to the CNS", and name "hydration status as a potential
     confounding factor, particularly affecting Na+ and Ca2+ levels" (Lyckenvik et al. 2025, full text).
   - *A review, on ions in general.* "Ions in the brain are regulated independently from plasma levels by active
     transport across choroid plexus epithelium and cerebral capillary endothelium, assisted by astrocytes" (Somjen
     2002, abstract, its opening sentence; a statement about brain ions as a class, not a measurement of Na+).
   - *Cerebrospinal fluid and brain tissue in the same experiment; rats, plasma Na+ lowered to 103-109 meq/l over 3 to
     6 hours in two ways* (Melton and Nattie 1983, abstract, read through the PubMed connector on 12 December 2026 after
     the substance check named it, and again the same day for this correction; DH is dilutional and IH isosmotic
     hyponatraemia).
     - *Cerebrospinal fluid, a concentration.* "During DH, CSF [Na+], [Cl-], and osmolality decreased as predicted by
       passive dilution by the water load. During IH, these variables exhibited little change". So over hours CSF Na+
       followed plasma water, and with osmolality held the CSF's Na+ changed little against a plasma Na+ some 35 meq/l
       lower (the 35 is this pass's subtraction from a plasma value of about 140, which the abstract does not give).
     - *Brain tissue, a content, in the next sentence of the abstract, which this point left out until the verification
       named it* (section 8, R1). "Brain water was unchanged during IH despite significant reduction of brain Na+ and
       Cl- content suggesting that tissue ions lost were replaced by other osmoles." So in the same isosmotic
       hyponatraemia in which CSF Na+ changed little, the tissue lost Na+ within the same 3 to 6 hours; the abstract
       gives no figure for that loss. In DH the tissue lost Na+ as well, and there the abstract gives the figure and the
       compartments: "Cell volume increased as predicted by passive swelling while the extracellular volume (Cl space)
       decreased", and "Tissue Na+ and Cl- decreased by 21 and 28%".
     - *Interstitial fluid.* The abstract gives no interstitial concentration in either condition, and compartment
       volumes for DH only. Its closing sentence names the routes by which the tissue's extracellular fluid is reduced
       in DH: "bulk flow of extracellular fluid to CSF or ... ion and water movement across the blood-brain barrier".
   - *Brain tissue, a content; rats, hyponatraemic for 2 to 14 days.* "Brain Na+, K+ and Cl- and multiple organic
     osmolytes ... decreased markedly by 2 d of hyponatremia, and ... then remained at these reduced levels"
     (Verbalis and Gullans 1991, abstract). This is tissue content, not an interstitial concentration, and the
     abstract frames it as adaptation, "volume regulatory losses of both extracellular and intracellular electrolytes".

   What these carry is narrower than this point first said, and narrower again than its first correction said (that
   correction wrote "[Na+]o" in the three statements that follow, which the sources show for cerebrospinal fluid only;
   section 8, R1).

   *Measured, by compartment.* Cerebrospinal fluid: CSF Na+ sits in a narrow band in people; in rats it is diluted
   with body water; and it changed little over 3 to 6 hours when plasma Na+ was lowered with osmolality held. Brain
   tissue: its Na+ content fell in that same isosmotic experiment with brain water unchanged, fell by 21 per cent in
   the dilutional one with the extracellular volume reduced, and is lower after 2 to 14 days of hyponatraemia.
   Interstitial fluid, which is the pool the graph holds (`NEURON_MAM02519e`, the Na+ outside the neuron): no source
   in this point measures its concentration.

   *Inferred, and how far.* A content is concentration times volume summed over the compartments of the tissue, so a
   fall of Na+ content at unchanged total water is compatible with three things the abstract does not separate for
   IH: the interstitial concentration moving toward plasma; a smaller extracellular volume at an unchanged
   concentration (which is what the abstract reports for DH, by the Cl space); or a loss of Na+ from cells. The
   authors' own reading is of the tissue as a whole ("tissue ions lost were replaced by other osmoles"). So whether
   interstitial Na+ followed plasma Na+ when osmolality was held is **not shown either way**: the CSF result does not
   show that it stayed, and the tissue result does not show that it fell. What the tissue result does show is a net
   movement of Na+ out of the brain within hours of a lower plasma Na+, at held osmolality as well as with a water
   load. That is a measured net exchange between the tissue and the fluids around it of the kind point 2 infers from
   the tracer constant, and it means the cerebrospinal fluid's steadiness cannot be read as the tissue's.

   *For the pool the graph holds.* Its level is not measured here; the cerebrospinal fluid is the nearest fluid that
   is, and it is a neighbouring compartment and not the pool. Whether the level is set by transport at the choroid
   plexus and the barrier, by osmotic equilibrium with body water, by plasma Na+ itself, or by more than one of them,
   is not settled by the sources read, and no comparison with K+ is drawn from them. Nothing in this point bears on
   whether a pore's flux moves the pool, which is points 1 and 2. The first wording of this point ("over days the
   extracellular Na+ of the brain follows plasma Na+, which is the opposite arrangement to K+", labelled measured) is
   withdrawn (section 8).

**Answer to D2.** Over the timescale the model reads, extracellular Na+ does not follow pore flux. It is held by the
pump's return flux at once (derivation) and by exchange with blood and cerebrospinal fluid within hours (inferred from
a measured rate). What sets the level it is held at is not settled here (point 3). What the sources read show moving
it, or moving what was measured beside it: a change of body water, which over hours dilutes the cerebrospinal fluid's
Na+ and lowers the tissue's Na+ content (dilutional hyponatraemia; the interstitial concentration itself was not
measured); a lower plasma Na+ at held osmolality, which over the same hours lowered the tissue's Na+ content while the
cerebrospinal fluid's Na+ changed little (so whether the interstitial concentration moved is not shown); the collapse
of the ion gradients in spreading depression and ischaemia; and, with its cause open, deep isoflurane in slices
(point 1). A change in the flux of one
population of sodium pores is not among the things measured or derived to move it.

What is not settled. (i) The 2.3-hour figure is one tracer study as a review reports it; the primary paper (Cserr et
al.) was not read. (ii) No source read measures interstitial [Na+] over days of a sustained change in neuronal sodium
conductance (a channel gain of function, a chronic treatment), so the steady-state constancy is inferred from the
balance and the exchange rate, not observed directly. (iii) The 7 November record's gap for Cl-o is untouched here.
(iv) What sets the level of [Na+]o, and whether it follows plasma Na+ when osmolality is held: the sources of point 3
measure cerebrospinal fluid and tissue content, not the interstitial concentration. (v) Why [Na+]o stays lower under
isoflurane in perfused slices (point 1).

## 4. D3. Which representation is closest to physiology

**The edge as built, with its weight: not this one.** It says that any sodium pore's or sodium-coupled carrier's flux
lowers one shared extracellular pool, and that the lowered pool lowers the flux of all 28 consumers by mass action, at
the same unit weight and one learned gain as the depletion of a scarce metabolic substrate. Against it: (measured)
extracellular Na+ moves by 3 to 5 per cent under afterdischarges or deep isoflurane (cause open, section 3 point 1),
and not detectably in ordinary function;
(inferred) at steady state it does not move with pore flux at all (D2); (structure) the build's own
item 37 already holds the pool clamped for its edge into `VM_c`. The size the route has in the encoder is not tied to
any of this: on H (8 December 2026, uniform gains) it was 99 per cent of the first-order effect of SCN7A on `VM_c`
under option (c), and about 1 per cent of the direct edge once Nax has one (the trace's fixed points at g = 0.9: -1.3e-4
as built against +1.34e-2 with a sodium-only edge), and it moves with a gain that all `depletes_substrate` entries of
the graph share and with the `forward_cone` divisor. Under option (b) it is small at VM_c, comparable to bound (b) of
2.4, but that is a coincidence of divisors, not a sourced magnitude. The route also reaches the 11 sodium-coupled
carriers (a gain at Nav lowers monoamine, GABA and glutamate uptake through the shared pool, and a gain at any carrier
lowers every pore's drive), for which no source read gives any support.

**A weaker edge: no sourced weight exists for the steady state.** The sources bound the true value between 0 (steady
state with exchange) and the closed-compartment redistribution of bound (b), which is a transient of hours. A weaker
edge would need either a learned gain of its own, which the owner's rule of 9 December 2026 reads against ("i'm not
going to be suggesting learning that many extra things"), or a set weight, and the only value the evidence supports for
the state the model reads is 0. A set weight would also have to sit on the parent `substrate_of` edge, which the
derived entry inherits, and so would weaken the forward mass-action edge with it.

**A clamped extracellular Na+ pool with no depletion edge: the closest of the four for the state the model reads.**
It is what D2 finds, it matches item 37's treatment of the same pool, and the encoder already has the precedent in
kind: "carriers get no depletion edge. A carrier pool is recycled ... so one consumer slowing down barely moves the
pool". Extracellular Na+ is the same case for a different reason (a pool refilled by the pump and by the body's
extracellular fluid). Two things the owner would be choosing with it, which the code read raises and this pass does
not settle:

- *How far the clamp reaches.* The 28 derived depletion entries are not the only edges that move this pool. On H, 338
  stored `changes_ion_pool` edges from Human-GEM transport reactions enter it, 321 of them with sign -1, and they lower
  the same 28 consumers by the same route. The physiology of D2 is the same for them. A clamp that removes only the
  derived entries leaves that route; a pool that receives and passes nothing on (as a currency node does), or that has
  no entering edges, closes both. Which form is an engineering choice once the physiology is ruled.
- *What a clamp gives up.* (1) Transients: the seconds-to-minutes fall of [Na+]o in intense activity, which a
  steady-state model does not read (the same limit item 37 states for K+). (2) The systemic route: hyponatraemia and
  hypernatraemia do change neuronal function through [Na+]o and osmolarity (Somjen 2002: "Iso-osmotic low Na+
  concentration also enhances voltage-dependent Ca2+ currents and synaptic transmission"), and a perturbation that
  acts by changing plasma sodium would need to reach the pool. On H nothing does: the pool's entering edges are the
  neuron-side reactions only, so no route is lost that exists today, but the clamp should be recorded as "held; what
  sets its level is not settled here", not as "constant": a change of body water reaches the cerebrospinal fluid's
  Na+, and a lower plasma Na+ reaches the tissue's Na+ content within hours even with osmolality held (both Melton and
  Nattie 1983, section 3 point 3; neither is a measurement of the interstitial concentration), and the graph models
  neither of those nor whatever sets the level. Since the second fix this limit is stated as wider than before: the
  body-side route is not only through water. (3) Nax: its physiological gate is [Na+]o in
  the range that changes of body sodium and water move it over; item 37a already flags that "nothing in the graph gates the edge".

**Another representation: a private pool per cleft.** The cleft models of 2.3 would support, at most, a self-limiting
term on a synaptic receptor's own current during the current. That is a property of the pore's effective conductance
on the millisecond scale; nothing measured supports it, it is not a steady state, and it is not a shared pool. Not
proposed.

**The justification the first Modelling rule asks for.** The proposal is the physiological version, so none is owed
for it. If the owner keeps the edge as built, or a weaker one, the justification to record would have to say why a pool
that the sources find held at steady state is modelled as depleted; this pass found no numerical or physiological
reason for it in the code or the registration. The edge is there because the stoichiometric rule is applied to every
non-carrier substrate edge alike, not because extracellular Na+ was considered.

**Measured, inferred, unsettled.**

| | |
|---|---|
| Measured | [Na+]o falls 4-7 mM in afterdischarges (cat cortex, one laboratory, 1982; abstract) and 8 mM under isoflurane at burst-suppression concentrations (rat cortical slices, 2023; abstract; the same study found Na+/K+-ATPase activity down by more than 25 per cent in a separate assay and the abstract does not attribute the fall to it); to 60 mM only in spreading depression and ischaemia. [K+]o rises to 9-12 mM in seizures (a review of several laboratories), from 3 to about 10 mM and then 55 mM in spreading depression and ischaemia, and by 0.9 mM under isoflurane. Na+ leaves brain parenchyma with a rate constant of 0.43 per hour (one tracer study, via a review). Human CSF Na+ sits in a 146-149 mmol/l band (n = 42), 5 per cent above serum (n = 28), with a correlation with serum that does not survive correction for multiple comparisons. In rats CSF Na+ falls in dilutional hyponatraemia as passive dilution predicts and changes little in isosmotic hyponatraemia, over 3 to 6 hours, while brain tissue Na+ content falls in both (by 21 per cent in the dilutional one; no figure for the isosmotic one, where brain water was unchanged) (abstract; CSF is a concentration, tissue a content, and no interstitial concentration is given). Brain tissue Na+ content is lower after 2 to 14 days of hyponatraemia (abstract; content, which its authors frame as volume-regulatory loss). |
| Inferred | The Nernst and mass-action consequences of those changes (1 and at most 5 per cent for Na+; +32 mV for K+). The steady-state balance (no net sink on the interstitium). The two bounds of 2.4. That a deficit of interstitial Na+ is made good by exchange with blood and cerebrospinal fluid within hours. That the route is therefore absent at the state the model reads. |
| No source settles | The interstitial Na+ concentration itself in hyponatraemia (the sources measure CSF and tissue content). Whether it follows plasma Na+ when osmolality is held (CSF Na+ changed little while tissue Na+ content fell). What sets the level of [Na+]o: transport at the choroid plexus and barrier, osmotic equilibrium with body water, plasma Na+ itself, or more than one. Whether the Na+ fall and the K+ rise of intense activity are equal and opposite (stated only in one laboratory's summary of undetermined review). Why [Na+]o stays 8 mM lower under isoflurane in perfused slices (abstract only). Na+ in a synaptic cleft or a perisynaptic or perivascular space (models only, or nothing). Interstitial Na+ over days of a sustained change in neuronal sodium conductance. The size of the cleft depletion in Jaeger and Tveito (figures not read). Whether any label in the data acts through plasma sodium. |

## 5. D4. The other pools that receive derived depletion entries (named, not settled)

From H, read-only, 12 December 2026 (`substrate_of` edges leaving the node = derived depletion entries entering it).
Each is its own case under "Related decisions are decided one by one"; nothing above is precedent for any of them.

Neuronal pools, extracellular:

- `NEURON_MAM02200e`, K+ (extracellular): **7** (`RCT_1296046` inward-rectifier K+ entry, the two 5-HT3 reactions,
  `RCT_426086` NKCC, `RCT_937311` and `RCT_9727198` H+/K+-ATPases, `RCT_936897` the Na+/K+-ATPase). It also has 28
  stored entering edges (18 `product_of`, 10 `changes_ion_pool`) and one `inhibits` edge onto `RCT_210420`. The 7
  November record found the steady-state answer for K+ to be a reservoir as well, but K+ is the ion whose transients
  and state-dependent baseline are large and regulated at the barrier, so its case differs from Na+'s.
- `NEURON_MAM01442e`, Cl- (extracellular): **0** on H (no `substrate_of` edge leaves it; it receives 50
  `changes_ion_pool` edges and passes nothing on).
- `NEURON_MAM02519e`, Na+ (extracellular): 28, this record.

Neuronal pools and stores, not extracellular, listed because the same derived relation reaches them:
`NEURON_MAM02519c` Na+ cytosol 3; `NEURON_MAM02200c` K+ cytosol 22; `NEURON_MAM01413c` Ca2+ cytosol 11;
`NEURON_MAM01442c` Cl- cytosol 0; the calcium stores `NEURON_MAM01413r` 3, `m` 2, `i` 2, `l` 2.

Other extracellular nodes (compartment `e`; 1,686 metabolite nodes on H):

- 1,637 non-currency extracellular metabolites have at least one `substrate_of` edge (3,854 edges, so 3,854 depletion
  entries), nearly all Human-GEM. Among them the transmitters and modulators in the interstitial fluid: glycine 33,
  glutamate 16, serotonin 14, acetylcholine 12, dopamine 12, histamine 10, noradrenaline 9, adenosine 7, D-serine 2;
  and the amino acids (serine 39, tyrosine 38, tryptophan 36, phenylalanine 34, and so on).
- `MAM01442e`, Human-GEM "chloride" (extracellular), is **not** flagged currency on H and has 72 `substrate_of` edges,
  so it receives 72 depletion entries and passes them on, while `MAM02144e` "Cl-" is currency. Whether that flag is
  intended was not looked into.
- 42 extracellular currency nodes receive depletion entries and pass nothing on, so the entries are inert: `MAM02519e`
  Na+ (510 substrate edges), `MAM02039e` H+ (337), `MAM01413e` Ca2+ (18), `MAM02144e` Cl- (10), `MAM02046e` HCO3- (7),
  `MAM02200e` K+ (6), `MAM01371e` ATP (4), `MAM02482e` Mg2+ (3) among them. Extracellular Ca2+ has no neuronal pool
  (decision 9.113), so no depletion route exists for it; the measured cleft depletion in the literature is of Ca2+, and
  that case was not examined here.

## 6. Works relied on, and the copy read (for licence verification and bib entries, which are not this pass's)

Saved copies are in the pass folder `<scratchpad>/fable_queue_1212/DEPL_pages/`, each with a `.json` holding its
address, time and SHA-256. "Europe PMC record" is the REST search result holding the abstract.

| Work | Identifiers | Copy read | Used for |
|---|---|---|---|
| Dietzel I, Heinemann U, Hofmeier G, Lux HD. Stimulus-induced changes in extracellular Na+ and Cl- concentration in relation to changes in the size of the extracellular space. Exp Brain Res 1982;46:73-84 | PMID 6279427; doi 10.1007/BF00238100 | Abstract: PubMed connector; Europe PMC record `24cdb34fb7b07153.txt` | 2.1 |
| Dietzel I, Heinemann U. Dynamic variations of the brain cell microenvironment in relation to neuronal hyperactivity. Ann N Y Acad Sci 1986;481:72-86 | PMID 3468867; doi 10.1111/j.1749-6632.1986.tb27140.x | Abstract: PubMed connector; `0327f9f029d40878.txt`. A proceedings volume whose review is not stated where read. Nothing is asserted from it: its like-for-like statement is reported in 2.2 as unconfirmed, and the claims it was first cited for now rest on Dietzel 1982 (Na+ fall, shrinkage), Raimondo 2015 and Hansen and Zeuthen 1981 (K+ rise) | 2.2 (reported, not relied on) |
| Hansen AJ, Zeuthen T. Extracellular ion concentrations during spreading depression and ischemia in the rat brain cortex. Acta Physiol Scand 1981;113:437-45 | PMID 7348028; doi 10.1111/j.1748-1716.1981.tb06920.x | Abstract: PubMed connector; `04e59b33cea64d15.txt` | 2.1, 2.2 |
| Somjen GG. Ion regulation in the brain: implications for pathophysiology. Neuroscientist 2002;8:254-67 | PMID 12061505; doi 10.1177/1073858402008003011 | Abstract: PubMed connector; `d6e9fbac52d2bd8e.txt` | 2.1, 3, 4 |
| Raimondo JV, Burman RJ, Katz AA, Akerman CJ. Ion dynamics during seizures. Front Cell Neurosci 2015;9:419 | PMID 26539081; PMC4612498; doi 10.3389/fncel.2015.00419; in `docs/references.bib` as `raimondo2015ion` | Full text: Europe PMC XML `b30c0c5932dbc705.txt` | 2.1, 2.2 |
| Reiffurth C, Berndt N, et al. Deep isoflurane anesthesia is associated with alterations in ion homeostasis and specific Na+/K+-ATPase impairment in the rat brain. Anesthesiology 2023 | PMID 36893015; doi 10.1097/ALN.0000000000004553 | Abstract: Europe PMC record `d39887c415688e0b.txt` (first met in a Consensus result; the quotation is from the Europe PMC abstract). Not open access; the full text was not read, so the isoflurane percentage, the bath's Na+ and the duration of the recordings are not held | 2.1, 3 |
| Rasmussen R, O'Donnell J, Ding F, Nedergaard M. Interstitial ions: a key regulator of state-dependent neural activity? Prog Neurobiol 2020;193:101802 | PMID 32413398; PMC7331944; doi 10.1016/j.pneurobio.2020.101802 | Full text (author manuscript): Europe PMC XML `853eefc76e82a1c5.txt` | 2.1 (an absence) |
| Attwell D, Iles JF. Synaptic transmission: ion concentration changes in the synaptic cleft. Proc R Soc Lond B 1979 | PMID 42066; doi 10.1098/rspb.1979.0095 | Abstract: Europe PMC record `3fba5fe3b75549bc.txt`. Not open access | 2.3 |
| Jaeger KH, Tveito A. Accurate computation of ionic concentrations in the synaptic cleft requires the full Poisson-Nernst-Planck (PNP) equations. PLoS Comput Biol 2026 | PMID 42207852; PMC13235942; doi 10.1371/journal.pcbi.1014341 | Full text: Europe PMC XML `855ba4e88a98a5a5.txt`; figures not read | 2.3 |
| Hladky SB, Barrand MA. Fluid and ion transfer across the blood-brain and blood-cerebrospinal fluid barriers; a comparative account of mechanisms and roles. Fluids Barriers CNS 2016;13:19 | PMID 27799072; PMC5508927; doi 10.1186/s12987-016-0040-3 | Full text: Europe PMC XML `1948074646df0dd6.txt` | 3 |
| Smith QR, Rapoport SI. Cerebrovascular permeability coefficients to sodium, potassium, and chloride. J Neurochem 1986;46:1732-42 | PMID 3084708; doi 10.1111/j.1471-4159.1986.tb08491.x | Abstract: PubMed connector; `2253a6b726b44774.txt` | 3 |
| Lyckenvik T, Forsberg M, et al. Ion concentrations in CSF and serum are differentially and precisely regulated. Brain Commun 2025 | PMID 40462862; PMC12129886; doi 10.1093/braincomms/fcaf201 | Full text: Europe PMC XML `4e23540de586963c.txt`; abstract record `242baeef27c42461.txt` | 2.1, 3 |
| Melton JE, Nattie EE. Brain and CSF water and ions during dilutional and isosmotic hyponatremia in the rat. Am J Physiol 1983;244:R724-32 | PMID 6846578; doi 10.1152/ajpregu.1983.244.5.R724 | Abstract: PubMed connector, read 12 December 2026 by the fix pass; saved as `melton1983_pmid6846578_pubmed_connector_abstract.txt` with its `.json` (SHA-256 `0abd0b93976f814f...`); read again through the connector on 12 December 2026 by the second fix. A second rendering, the Europe PMC record, was saved by the second mechanical check (`<scratchpad>/mech2_depl/pages/melton_epmc_6846578.json`), and every fragment quoted in section 3 point 3 is word for word in both (compared by script, 12 December 2026). The abstract gives CSF concentrations and tissue contents, no interstitial concentration, and no figure for the tissue's Na+ loss in isosmotic hyponatraemia | 3, 4, 7 |
| Verbalis JG, Gullans SR. Hyponatremia causes large sustained reductions in brain content of multiple organic osmolytes in rats. Brain Res 1991;567:274-82 | PMID 1817731; doi 10.1016/0006-8993(91)90806-7 | Abstract: PubMed connector; `c5a67c638c700132.txt` | 3 |

Read and not relied on: Lux, Heinemann and Dietzel 1986 (Adv Neurol 44:619, PMID 3518349; a book-series chapter whose
review is not stated; its abstract's "the corresponding current loop in the ES is predominantly carried by Na and Cl,
the majority ions" is consistent with 2.2 and nothing rests on it); Heinemann and Dietzel 1984 (PMID 6090607) and
Dietzel et al. 1980 and 1989 (PMIDs 6254790, 2523337), which concern K+ and the size of the extracellular space;
Breslin et al. 2018 (seen only as a Consensus excerpt). A bioRxiv preprint on sodium fMRI that the search returned was
not read and is not used. Works cited through the 7 November record (Nicholson and Sykova 1998; Duesterwald et al.
2018) were not reread.

Sources that failed and what was tried next. PubMed's search returned nothing for the cleft, hyponatraemia and
sodium-microelectrode queries as first worded (its terms are joined by AND); the Consensus index was searched next and
returned the works above. Europe PMC timed out on three requests (the DOI lookup, PMC5508927, PMC4612498); each was a
transient answer and the same address was requested again after 40 seconds and read. No site refused the reader, and no
permission request was made or left unanswered. No page read carried text addressed to an AI assistant.

Quotations in this record were copied from the PubMed connector's abstracts or the saved Europe PMC copies. The
plain-text files `*_text_derived.txt` were made by this pass by stripping tags, so a full-text quotation should be
checked against its XML in the mechanical check (in the XML "Na+" is not spaced).

## 7. Questions for the owner

1. **Is the extracellular Na+ pool held fixed at the state the model reads?** The pass proposes yes: no reaction's flux
   lowers it and it lowers no pore's or carrier's flux, on D1 and D2, recorded as "held; what sets its level is not
   settled here". The second fix (section 8, R1) leaves this proposal as it is and narrows what stands behind the
   words after the semicolon: the level was measured in cerebrospinal fluid and as tissue content, not in the
   interstitial fluid the pool stands for, and in rats the tissue lost Na+ within hours of a lower plasma Na+ even
   with osmolality held, while the cerebrospinal fluid's Na+ changed little. So "held" here means not moved by pore
   flux; it does not mean independent of plasma.
2. **If yes, how far does the clamp reach?** Only the 28 derived `depletes_substrate` entries (as carriers are
   treated), or also the 338 stored `changes_ion_pool` edges from Human-GEM transport reactions into the same pool,
   which carry the same route? The physiology found here does not distinguish them.
3. **Are the systemic route and Nax's gate accepted as stated limits?** A clamped pool cannot carry a perturbation that
   acts through plasma sodium or body water, and leaves Nax ungated, as item 37a already
   records. Nothing in the graph feeds the pool
   from the body side today. Changed by the second fix: this limit is wider than the question first put it. Before, the
   record said the pool "did not follow plasma Na+ over hours when osmolality was held", which made body water the one
   body-side route; that was a statement about cerebrospinal fluid, and in the same experiment the tissue's Na+
   content fell. So a perturbation that lowers plasma Na+ without changing osmolality may also reach the pool, and the
   clamp would not carry it; whether it does reach the interstitial concentration is not shown by the sources read.
4. **Do the other pools of D4 each get their own pass?** Extracellular K+ first (7 depletion entries; the ion for which
   the answer could differ), then the cytosolic pools and stores, the non-currency Human-GEM `MAM01442e` chloride, and
   the interstitial transmitters, whose depletion by uptake is real physiology and probably should stay.
5. **Are the abstract-only sources enough to rule on?** Dietzel 1982, Hansen and Zeuthen 1981, Reiffurth 2023, Attwell
   and Iles 1979, Smith and Rapoport 1986, Verbalis and Gullans 1991, Somjen 2002 and Melton and Nattie 1983 were read
   as abstracts (the last two added to this list by the second fix; the full text of Melton and Nattie would give the
   size of the tissue's Na+ loss in isosmotic hyponatraemia and its compartment volumes there, which is what would
   say whether the interstitial concentration moved); Cserr's tracer study
   only through the review. If the owner wants the full texts, they are subscription papers and would need the owner's
   access.

## 8. Corrections after the checks (12 December 2026)

The substance check (`depletes_substrate_extracellular_sodium_2026-12-12.check.md`) raised four blocking findings; the
mechanical check raised none. Each was fixed in place the same day, after the sources were read again, and the log is
`depletes_substrate_extracellular_sodium_2026-12-12.fix.progress.md`. The proposal (a clamped pool with no depletion
edge) is unchanged; the wording of question 1 is changed.

- **B1, withdrawn.** Section 3 point 3 said, labelled measured, that the body's sodium and water balance sets [Na+]o
  and that "over days the extracellular Na+ of the brain follows plasma Na+, which is the opposite arrangement to K+".
  Its three sources do not carry that, and Somjen's opening sentence and the conclusion of Lyckenvik et al., both left
  out before, read against it. The point now lists the measurements, adds Melton and Nattie 1983, and leaves what sets
  the level open. "Held at the systemic level" is replaced by "held; what sets its level is not settled here" in
  sections 4 and 7, and the answer to D2 and the summary table follow.
- **B2, corrected.** "3% isoflurane" and "neocortical" were not in the abstract read and are removed (the abstract
  says "cortical slices" and gives no percentage). The sentence reading the Na+ fall as the measured effect of an
  impaired pump is withdrawn: the abstract does not attribute the one to the other. The observation is now presented
  as one the steady-state balance has to accommodate, with its cause open.
- **B3, corrected.** The serum values of Lyckenvik et al. are from the 28 participants with a serum sample, not all 42.
- **B4, corrected.** The K+ rise now rests on Raimondo et al. 2015 and Hansen and Zeuthen 1981, the Na+ fall and the
  shrinkage on Dietzel et al. 1982. The like-for-like statement of Dietzel and Heinemann 1986, a work whose review is
  not stated, is reported as that laboratory's and not asserted.

### Second fix, after the verification (12 December 2026)

The verification (`depletes_substrate_extracellular_sodium_2026-12-12.recheck.md`) found B2, B3 and B4 met and B1 met
except for one residue, R1, fixed here in place; the log is
`depletes_substrate_extracellular_sodium_2026-12-12.fix2.progress.md`. The abstract of Melton and Nattie 1983 was read
again first.

- **R1, withdrawn and corrected.** The first fix wrote, in section 3 point 3, "[Na+]o sits in a narrow band; it is
  diluted with body water; and it did not follow plasma Na+ over hours when osmolality was held", and ended the Melton
  and Nattie bullet "with osmolality held it changed little against a plasma Na+ some 35 meq/l lower". Every
  measurement behind those statements is of cerebrospinal fluid, and the abstract's next sentence, left out, reads the
  other way for the tissue ("Brain water was unchanged during IH despite significant reduction of brain Na+ and Cl-
  content ..."). Point 3 now names the compartment of each measurement, quotes that sentence and the abstract's
  figures for the dilutional case, and separates what is measured (CSF concentration, tissue content) from what is
  inferred (nothing firm about the interstitial concentration; a net loss of tissue Na+ to a lower plasma Na+ within
  hours). The answer to D2, "What is not settled", limit (2) of section 4, the Measured and "No source settles" rows
  of the section 4 table, and the Melton and Nattie row of section 6 follow.
- **What it changes.** The proposal (a clamped pool with no depletion edge) is unchanged: it rests on points 1 and 2
  of section 3, and the tissue's loss of Na+ within hours is in keeping with point 2. Question 1 keeps its proposal
  and says what "held" does and does not mean. **Question 3 is changed in substance**: the limit a clamp accepts is
  wider, since the body-side route to the tissue is not only through water. Question 5 now lists Somjen 2002 and
  Melton and Nattie 1983 among the sources read as abstracts.
