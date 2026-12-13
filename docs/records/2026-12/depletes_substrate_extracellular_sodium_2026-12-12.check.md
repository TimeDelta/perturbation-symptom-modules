Model self-report: claude-fable-5-2 (Fable 5.2)

# Independent check of substance: pass DEPL (the derived depletion edge and the extracellular sodium pool)

12 December 2026. Checked: `depletes_substrate_extracellular_sodium_2026-12-12.md`, its progress log, the mechanical
check's log (Opus, round 1, logged to its step 5) and the saved pages in `<scratchpad>/fable_queue_1212/DEPL_pages/`.
This check wrote only this file and `depletes_substrate_extracellular_sodium_2026-12-12.check.progress.md`. It changes
nothing in the record and rules nothing. Graph: every count below was re-taken on **H**, the Opus pass's scratch build
of 8 December 2026 at head `4c764622` (`<scratchpad>/nax_edge_challenge_1208/chk_H`, 36,896 nodes, 261,059 stored
edges, option (c) for Nax); it is not a release.

## Verdict

**The main conclusion survives the attempt to refute it.** At the state the model reads, the sources and the balance
argument do not support a shared extracellular Na+ pool that one sodium pore's flux lowers for all the others; a
clamped pool is the version closest to physiology of the four considered. The code reading, the counts on H, the
trace numbers and the arithmetic of 2.2 and 2.4 hold.

**Four statements do not stand as written and should be corrected before the record is shown as verified** (B1 to
B4). None of them reverses the proposal. B1 changes the wording the owner would be ruling on in question 1.

## Blocking findings

**B1. D2 point 3 is not supported as stated, and is labelled "measured".** The heading reads "What then sets [Na+]o is
the body's sodium and water balance, not local flux (measured)", and the paragraph ends "over days the extracellular
Na+ of the brain follows plasma Na+, which is the opposite arrangement to K+". Read in context, the three sources
cited do not carry that:

- Lyckenvik et al. 2025 conclude the opposite in general: "CSF ion concentrations are precisely regulated, largely
  independent of serum levels" (saved full text). The Na+ correlation is, as the record itself quotes, "significant
  only before adjusting for multiple comparisons", and the authors question whether it "represents a direct ionic
  equilibrium with serum" or dilution.
- Somjen 2002, whose abstract the record quotes twice, opens with a sentence the record leaves out: "Ions in the brain
  are regulated independently from plasma levels by active transport across choroid plexus epithelium and cerebral
  capillary endothelium, assisted by astrocytes" (saved abstract `d6e9fbac52d2bd8e.txt`). It cuts against point 3 and
  should be quoted beside it.
- Verbalis and Gullans 1991 measure tissue content (the record says so), and their abstract frames the loss as "volume
  regulatory losses of both extracellular and intracellular electrolytes", an adaptation, not the interstitial
  concentration tracking plasma.

A source the record did not try bears directly on it. According to PubMed, Melton and Nattie 1983 (PMID 6846578,
[doi](https://doi.org/10.1152/ajpregu.1983.244.5.R724); abstract read by this check, not saved) lowered plasma Na+ to
103-109 meq/l in rats over 3 to 6 hours two ways: "During DH, CSF [Na+], [Cl-], and osmolality decreased as predicted
by passive dilution by the water load. During IH, these variables exhibited little change." So what CSF Na+ followed
was plasma water (osmolality), and with osmolality held it changed little over hours against a plasma Na+ some 35
meq/l lower. What the sources support is narrower: [Na+]o sits in a narrow band, is diluted or concentrated with body
water, and which of barrier transport and osmotic equilibrium sets its level is not settled by the sources read. The
contrast with K+ ("the opposite arrangement") should go or be marked as inference.

Consequence: question 1's wording "held at the systemic level, which the graph does not model" rests on this point.
"Held, by the pump's return flux and by exchange across the barriers and with cerebrospinal fluid; what sets its level
is not settled here" is what the sources carry. The clamp itself does not depend on which it is.

**B2. Reiffurth et al. 2023 is read for more than the copy holds.** Three things:

- "3% isoflurane" (2.1 table, and the summary table of section 4) is not in the saved Europe PMC abstract
  (`d39887c415688e0b.txt`), which is the copy section 6 says the row was read from; it says "Isoflurane concentrations
  clinically relevant for burst suppression anesthesia". The figure has no saved source.
- D2 point 1 calls it "the reverse case ... the measured one: when the pump itself is impaired, [Na+]o does fall". The
  abstract does not attribute the Na+ fall to the pump: the pump assay and the Na+ measurement are separate results,
  and the in-silico model "reproduced the observed effects on extracellular potassium", not sodium. The causal link is
  the record's.
- It also does not confirm the steady-state algebra; it sits awkwardly with it. By the record's own balance, a cell at
  steady state delivers no net flux to the interstitium whether the pump is weak or strong, and the slice is perfused
  from a bath at 153 mM. A baseline held 8 mM below the bath is therefore either not a steady state (cells still
  loading), a volume effect, or a standing gradient across the slice's depth of the kind bound (a) of 2.4 says is
  negligible at 1 to 10 um. It is the one measurement at hand of a lasting fall of [Na+]o beside an open reservoir and
  should be presented as an observation the argument has to accommodate, with the abstract's silence on duration
  stated, not as support.

**B3. The serum values of Lyckenvik et al. are from 28 participants, not 42.** Section 2.1 gives serum 140 (138-141)
as "median and interquartile range over all 42 participants, Table 1". Table 1 in the saved full text has "N serum
28" (CSF N = 42), and the figure legend says "CSF (N = 42) and serum (N = 28)". Section 3's "n = 42" beside the
CSF:serum comparison needs the same correction.

**B4. The comparison of Na+ and K+ changes rests, for its key phrase, on a work of undetermined review without an
independent second source.** "of similar magnitude", the K+ ceiling of 10 mM and the 30 per cent shrinkage are quoted
from Dietzel and Heinemann 1986 (Ann N Y Acad Sci), which section 6 marks as a proceedings volume "whose review is not
stated where read; cited only beside Dietzel 1982". Dietzel 1982 is the same laboratory and the same cat experiments,
so it is not the independent source the standing rule asks for ("also cites an independent source of known peer
review"), and section 2.2's "Measured ... ('of similar magnitude', Dietzel and Heinemann 1986)" cites the chapter
alone. The repair is at hand inside the record: the K+ rise is independently in Hansen and Zeuthen 1981 (3 to about
10 mM) and the Na+ fall in Dietzel 1982, so the comparison can be made from those two without the chapter's phrase;
and the 2.2 sentence should say the like-for-like exchange was seen in one laboratory's afterdischarges, since the two
other rows do not show it (Hansen and Zeuthen: K+ up by 7 mM with "only small changes of the other ion
concentrations"; Reiffurth: Na+ -8.2 mM against K+ +0.9 mM).

## Non-blocking findings

Sources and their reading

1. **The refill time of D2 point 2 is an inference from a unidirectional tracer constant, held through one review.**
   The quotation is from a footnote whose own conclusion is only that "the net flux is too small to measure by these
   techniques". The review does read the tracer route as passive ("For a passive permeability this can be converted to
   a PS product"; later, paracellular electrodiffusion), so a deficit relaxing at about PS/V is a fair inference, but
   a net Na+ movement also needs a co-ion or a counter-ion, which the record does not say. According to PubMed, the
   abstract of the primary paper (Cserr et al. 1981, PMID 7223889,
   [doi](https://doi.org/10.1152/ajprenal.1981.240.4.F319)) uses 22Na as a control for barrier integrity and does not
   state 0.43 per hour, so the number is held only through Hladky and Barrand. Reading that abstract was a step the
   record could have taken instead of "the primary paper was not read".
2. **A second, independent measurement of the same exchange is already in the record and not used as one.** Smith and
   Rapoport's 1.4e-7 cm/s times a capillary surface of the order of 100 to 140 cm2/g (a textbook range, not read from a
   source here) is 0.05 to 0.07 cm3 h-1 g-1, against 0.069 and 0.074 in the review. Stated that way it answers the
   two-source rule for the rate; as written the record says the figure "is one tracer study" and does not say which
   second sources were tried.
3. **Measured net changes exist and were not tried.** According to PubMed, Cserr, DePasquale and Patlak 1987 (PMIDs
   3115115 and 3115116, [doi](https://doi.org/10.1152/ajprenal.1987.253.3.F522),
   [doi](https://doi.org/10.1152/ajprenal.1987.253.3.F530)) and Pullen, DePasquale and Cserr 1987 (PMID 3115117,
   [doi](https://doi.org/10.1152/ajprenal.1987.253.3.F538)) report that in acute hypernatraemia the rat brain gains Na+,
   Cl- and K+ over 30 to 120 minutes, that "uptake from plasma accounts for ... only a small fraction of the Na", and
   that "CSF is a major source of the volume regulatory gain of Na and Cl". That is a measured net timescale of the
   order the record infers, by a route (bulk flow from cerebrospinal fluid) other than the barrier permeability the
   record names. With Melton and Nattie 1983 (B1) these would move D2 point 2 from "inferred consequence" toward
   measured, and they qualify "made good from plasma". Abstracts only; a pass should read and save them.
4. **One more contrary abstract, noted and not weighed**: Hise and Johanson 1979 (PMID 527608,
   [doi](https://doi.org/10.1159/000115097)), uraemic rats: "the concentration gradient for Na (CSF to plasma) markedly
   increases", that is, CSF Na+ did not follow a falling plasma Na+.
5. **Restricted spaces were searched in two indexes only** (the record says so). Europe PMC's full-text search, which
   the project already uses, was not tried for cleft or perisynaptic Na+ measurements. The Nax literature on the range
   of cerebrospinal-fluid Na+ that gates the channel, which the record's own limit (3) of section 4 touches, was not
   used and would give a measured range for [Na+]o under changes of body sodium.
6. **Hansen and Zeuthen 1981**: "ischaemia is pump failure" is the record's gloss, not the abstract's (which proposes
   "changes of ionic permeability of brain cells"). Harmless to the argument; mark it as the record's.
7. **Jaeger and Tveito 2026, Attwell and Iles 1979, Raimondo et al. 2015, Rasmussen et al. 2020, Hladky and Barrand
   2016**: the quotations are in the saved copies and mean in context what the record takes from them. The record
   keeps model predictions apart from measurements for the cleft, states that Raimondo is not independent of Dietzel
   1982, and states the Rasmussen finding as an absence in one review. I searched the saved Rasmussen text for
   sodium: three occurrences in all, none about interstitial Na+; the absence holds. Jaeger and Tveito add that their
   simulations "cover a single vesicle release event", which supports the record's reading that the cleft result is
   not a steady state.

Measured, inferred and open

8. Apart from B1 and B2, the three are kept apart, and the table at the end of section 4 is a fair summary once "3%"
   and "with the pump impaired" are corrected and "loosely following it" is replaced by what B1 leaves.
9. **Bound (a) of 2.4 uses the free diffusion coefficient with no tortuosity.** The effective coefficient in brain
   interstitium is lower by about 2.6 (tortuosity near 1.6), which leaves 0.03 mM at L = 1 um but makes "at ten times
   the resting flux" true only for L of a few micrometres (L = 10 um at ten times the flux gives about 10 mM with the
   free value). The distance L between entry and pump is assumed, not sourced. The conclusion for rest stands.
10. **Bound (b) of 2.4**: "3 to 6 mV" and "2 to 5 per cent" are not derived on the page. The 12 per cent fall alone
    gives 26.7 x ln(128/145) = -3.3 mV; 0.5 to 1.2 mV over 20.6 mV is 2.4 to 5.8 per cent. The order of magnitude and
    the label "upper bound" hold; the steps should be written out.
11. **"Hours to a lifetime" is exact for a gene perturbation and looser for a medication.** Item 40 (3) is a registered
    limitation that the network settles fast against exposure; it does not say the state read is hours old. A refill
    of some hours is not "far inside" the time after a single dose. The point does not change the answer, because
    bound (b) caps the un-refilled case at a few per cent, but D2's answer leans on the refill more than it needs to.
12. **"About 1 per cent of the direct edge"** compares the as-built fixed point under option (c) (-1.326e-4, which
    includes the cytosolic route) with the total under a sodium-only edge (+1.341e-2, which includes the depletion
    route). It is a fair order of magnitude, not a measurement of the route under option (b); H was not rebuilt under
    (b). The record half says this ("a coincidence of divisors"); it should say the (b) figure was not measured.
13. The count "13,710 on the synthetic graph" was not found in the files this check searched and is not verified
    here. Nothing rests on it.

The proposal against the standing rules

14. **Closest to physiology**: the proposal is the physiological version for the state read, and the record gives the
    justification question the right way round (it is the edge as built that would need one). Agreed.
15. **Decided one by one**: followed for K+, Cl- and the D4 pools. One relation worth recording beside the ruling: if
    Na+ e alone is clamped, the Na+/K+-ATPase (`RCT_936897`) and the cation channels that take both ions would still
    deplete K+ e while leaving Na+ e untouched, so the two extracellular pools would be treated differently for the
    same reaction until K+ has its own pass.
16. **One method across populations**: not engaged by the proposal; no quantity is compared across populations with
    mixed methods. The Na+/K+ comparison of 2.2 uses the same technique (ion-selective microelectrodes) for both.
17. **No gene by analogy**: not engaged; the record puts no gene on any edge. The gene names beside reaction ids in
    section 1 are labels of the existing build and were not checked here.
18. **The owner's rule of 9 December 2026** is cited as reading against a learned gain. That rule is about how to read
    the owner's suggestions; for a session's own design it asks that a learned parameter be stated and justified. The
    argument against a weaker edge does not need it: no sourced weight exists for the state read, which the record
    also says.
19. **Source rules**: no refusal was met, timeouts were retried on the same address, no robots exception was used, and
    licences and bib entries are left to their own passes as the brief allows. The Breslin excerpt was read only in a
    Consensus result and nothing rests on it, as the record says. Reiffurth and Attwell and Iles carry no volume and
    pages (the mechanical check found the same).

Code and graph

20. Re-measured on H: 338 `changes_ion_pool` edges (321 at -1, 17 at +1) and 1 `product_of` into `NEURON_MAM02519e`;
    28 `substrate_of` out at weight 1; 16 of the 28 with an edge into `VM_c`; no edge from the pool into `VM_c`; K+ e
    7, Cl- e 0; `MAM01442e` 72 and not currency; `MAM02519e` 510 and currency. All as recorded. One addition for
    question 2: none of the 338 reactions is among the 28 consumers, and all are Human-GEM `MAR` transport reactions,
    so the "how far the clamp reaches" question is about a disjoint set of reactions whose evidence is the metabolic
    model, not the neuronal build.
21. Constants in `membrane_potential.py` (S_Na 0.0995, Na+ leak current 2.702 uA/cm2, E_Na +62.5 mV, V_rest -72.6 mV)
    and the item 40 quotations hold.

## What this check did not do

It did not read any full text the record read only as an abstract, did not save the six abstracts it found (they are
identified above for a pass to read and save), did not verify licences, did not rebuild H under option (b), and did
not repeat the mechanical quotation check beyond the passages re-read for context.
