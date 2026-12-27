Class: record. Recorded 27 December 2026. Append only.

# HTR1A's affinity for serotonin: the published range against the depletion nulls

**Filing note.** This is a Fable pass for decision 9.191 (`docs/open_decisions.md:301`), which on 27 December 2026
removed most of the physiology graph's learnable parameters and left the exception list open. For HTR1A the owner
answered "A Fable pass on the dispute first". The pass was asked one question: which evidence governs HTR1A's affinity
for serotonin, GtoPdb's published range of 0.2 to 0.794 nM or the in vivo depletion nulls that imply K at or above
about 9 nM at 1.4 nM ambient serotonin, and so whether the value can be fixed. **State: FINISHED, with gaps listed in
section 8** (the main ones: the primary papers behind GtoPdb's two range ends were not identified, because GtoPdb
refused the reader today and those papers' full texts are closed; every depletion study was read as an abstract, not
a full text; two licences are unverified). Repository read at commit 3eb2d8f4. Written by this pass: this file, its
progress log `htr1a_affinity_dispute_2026-12-27.progress.md`, and saved pages under
`data/raw/public_pages/fable_2026-12-27/htr1a/pages/` (third-party pages, to stay out of git). Nothing else was touched and
nothing was committed.

**How claims are marked.** A reading of the repository carries path:line and a short exact quotation. A reading of a
source carries its identifier and its saved copy with SHA-256 (the table in section 9). Arithmetic of mine is marked
"mine" and was run once, in Claude Science run `run_rkft2dy27gdwewns8zt6db0abv`; it is arithmetic on a competition
model and was taken on no graph release. "Needs further sourcing" marks what no source read here supports.

**One departure from the brief, for the session to tell the owner.** The brief asks for every claim as a quotation.
The harness this pass ran in limits word-for-word reproduction from works the pass fetched itself (one short
quotation in a reply). So sources fetched today are given as close paraphrase with a locator and the saved copy,
with one short quotation in section 1; sentences the repository already quotes are quoted as repository readings.
The saved copies hold the exact words, and the word-for-word check is owed to an Opus step (`CLAUDE.md`, "Models",
mechanical step 2).

## Summary

1. **The two are not in conflict, because they do not measure the same quantity.** GtoPdb's range is serotonin's
   affinity at the G-protein-coupled, agonist-high-affinity state of the recombinant human receptor in cell membranes.
   The depletion nulls are the absence of a change in the binding of an antagonist tracer that binds every receptor,
   coupled or not. A null bounds the product (share of tracer-visible receptors serotonin competes at) x (their
   baseline occupancy). It bounds K only if that share is 1, which every binding study read here contradicts.
2. **The "9 nM" is not a bound on K and has no standing as evidence about K.** The single-site model that produced it
   is refuted by the same in vivo literature: applied to the conscious-monkey experiment where a 20- to 35-fold rise
   in serotonin left the tracer unmoved, it would require K at or above about 140 to 250 nM (mine), a value that
   contradicts the 9 nM itself and every binding measurement.
3. **Under the uniform-method rule the difference is method-dependent and is not read as physiology.** Every other
   receptor's affinity in the graph comes from in vitro binding; HTR1A alone taking a number derived from in vivo
   tracer displacement would put a false difference between nodes.
4. **Recommendation: fix the value, and propagate a spread by reading the model at both ends.** Fix at the midpoint
   of GtoPdb's own range (pKi 9.4, 0.40 nM), by the same rule as the other receptors that carry a range. Read the
   model also at 0.2 nM and at 9.5 nM. The upper end is no longer "the null bound": it is the highest of the 18 human
   recombinant agonist-radioligand values ChEMBL holds, which the repository already counted, and it happens to sit
   where 37g's clamp top sat. The spread is real, but it is a spread of in vitro measurements, not a dispute between
   in vitro and in vivo.
5. **What remains honestly open** is not the dispute but three things the graph may or may not represent: the coupled
   share (25 to 74% in vitro depending on the preparation, argued to be lower in vivo), the temperature (the binding
   values are not at 37 degrees C and serotonin's affinity is temperature-dependent, magnitude unsourced), and the
   ambient value (the repository's 1.4 nM is "nearer a floor than a ceiling").

## 0. What the repository already held

- The bound's origin and wording: `docs/item37_rulings_draft_2026-11-13.md:594-598`, "HTR1A: K at or above about 9
  nM at 1.4 nM ambient serotonin, so headroom at or above 6.4".
- The widening: `docs/item37_rulings_draft_2026-11-13.md:641-642`, "GtoPdb's range for 5-HT1A (0.2 to 0.794 nM) lies
  wholly inside the region the depletion nulls contradict", and the owner's ground, `:646-647`, "i have a hard time
  believing that a 22x change of 5-HT1A will not move predictions". Registered at `docs/preregistration.md:3281-3285`.
- That the 9 nM has no source: `docs/records/2026-11/item37g_pass_check_2026-11-28.md:52`, "No primary quotation
  exists for 9 nM or for the 1.4 nM it rests on", and `:125-130`, which reconstructs it: "With binding rising by 1 +
  C/K on full depletion and C = 1.4 nM [...] K = 9 nM then means a rise of 15.6% (occupancy 13.5%) [...] A threshold
  of 16%, the top of Rabiner 2002's test-retest range [...] gives K at or above 8.75 nM".
- That GtoPdb's range disagrees with a second curation: `item37g_pass_check_2026-11-28.md:81-84`, "Human recombinant
  [3H]8-OH-DPAT binding is 18 values [...] 0.62-9.5 nM, median 1.55; one inside GtoPdb's 0.2-0.794 nM", and
  `:165-166`, a paper GtoPdb itself cites gives "5-HT Ki 18.7 nM at recombinant human 5-HT1A".
- That the null is not unanimous: `item37g_pass_check_2026-11-28.md:168-170` (Zimmer 2003).
- The ambient value: `docs/records/2026-12/r8_choice_2026-12-03.md:19`, "The value is 1.4 nM", `:26`, "Evidence
  range: 0.7 to 2.8 nM", and `:31`, "1.4 nM is nearer a floor than a ceiling".
- A two-state derivation and the pointer this pass follows up: `r8_choice_2026-12-03.md:201-204`, "My reading is that
  the single-site model, not the ambient value, is the weak link in that bound; it bears on 37g's HTR1A clamp and on
  decision 9.59's soft bound, and is left for the session to raise." That record borrowed its competing share R from
  5-HT2A "for want of a 5-HT1A figure" (`:185`). This pass supplies 5-HT1A figures.
- Why the block is unplaced: `docs/records/2026-12/learnable_graph_parameters_2026-12-27.md:100-103`, "Fixed at a
  point it would have to be fixed inside a disputed interval; the alternative item 37j already allows is to carry the
  spread and propagate it."

## 1. What the depletion nulls measure, and what a null implies

**Species, preparation and measurement.** All are measurements of the specific binding of a 5-HT1A ANTAGONIST tracer
in living brain before and after a manipulation of serotonin. The repository's entries quote each abstract
(`docs/references.bib:15651-15716`); re-read today (saved copies in section 9).

| Study | Species, subjects | Tracer | Manipulation | Result |
|---|---|---|---|---|
| Rabiner 2002, PMID 11848705 | human, 61-volunteer database; the number depleted is not in the abstract | [11C]WAY-100635 PET | tryptophan depletion and infusion | no change; test-retest "approximately 12% (range 9-16%)" (`references.bib:15651`) |
| Udo de Haes 2002, PMID 12211089 | human, six healthy men | [18F]MPPF PET | tryptophan-free drink against tryptophan infusion | no difference in binding potential |
| Praschak-Rieder 2004, PMID 15476688 | human, eight remitted patients on citalopram | [18F]MPPF PET | tryptophan depletion against sham | no effect "despite an 86% decrease in total plasma tryptophan" (`references.bib:15677`) |
| Maeda 2001, PMID 11252023 | rat | [carbonyl-11C]WAY-100635, PET and dissection | 5,7-DHT lesion, reserpine, fenfluramine | no change except in the raphe |
| Rice 2001, PMID 11682251 | mouse | [3H]WAY 100635 in vivo | pCPA depletion; fenfluramine and pCA release | no change |
| Zimmer 2003, PMID 12960198 | rat, anaesthetised, hippocampus | [18F]MPPF, beta-microprobe | p-ethynylphenylalanine | binding ROSE (the dissent) |

The same tracers were also tested against INCREASES in serotonin, which the bound's derivation did not use:

| Study | Species | Rise in extracellular serotonin (microdialysis) | Tracer change |
|---|---|---|---|
| Hume 2001, PMID 11400181 | rat, isoflurane | about 5-fold cortex, about 15-fold hippocampus | [11C]WAY 100635 down 10-20% in hippocampus only (`r8_choice_2026-12-03.md:158-163`) |
| Udo de Haes 2005, PMID 15827572 | rat, conscious | 30-fold (fenfluramine); 10-fold (citalopram + ketanserin) | [18F]MPPF reduced at 30-fold; unchanged at 10-fold |
| Udo de Haes 2006, PMID 16237679 | monkey, conscious, bolus-infusion PET | 20-fold and 35-fold in prefrontal cortex | [18F]MPPF binding potential unchanged |
| Bantick 2004, PMID 14985704 | human, 14 volunteers | (agonist medications flesinoxan, ziprasidone at centrally active doses) | [11C]WAY-100635 occupancy 8.7% and 4.6%, not significant |

**What the authors themselves conclude.** None concludes anything about serotonin's affinity. Udo de Haes 2002 reads
its null as meaning the change in serotonin needed to move the tracer is larger than tryptophan manipulation can
produce. Udo de Haes 2005 and 2006 both conclude, in the 2005 abstract's words, that "the majority of 5-HT1A receptors
is in the low-affinity state, in vivo". Bantick 2004 concludes that antagonist tracers bind both affinity states
equally while agonists prefer the high-affinity state. Hume 2001 reads its small effect as "a low baseline occupancy
of the 5-HT(1A) receptor by 5-HT in vivo" (`r8_choice_2026-12-03.md:162-163`). The reviews read today say the same:
Finnema 2015 (section on the serotonin system, "In summary" paragraph) concludes limited sensitivity of the
antagonist tracers; Colom 2021 (Discussion, paragraph opening "Measuring endogenous levels of serotonin by
competition") states that the coupled, high-affinity share is considered low in vivo so that serotonin competes with
only a small part of an antagonist tracer's binding pool; Razakarivony 2021 (section "Principle: antagonist versus
agonist") states that antagonists image the total pool and agonists the coupled state.

**What a null implies about K.** With F(C) = 1 - R*C/(C + K) the share of the tracer's sites free of serotonin, where
R is the share of tracer-visible receptors at which serotonin competes with affinity K, complete depletion raises
binding by 1/F(C0) - 1. A null therefore bounds R*C0/(C0 + K): the competing share times its baseline occupancy. It
becomes a bound on K only when R is taken as 1, which is what the 9 nM did
(`item37g_pass_check_2026-11-28.md:126`, "binding rising by 1 + C/K on full depletion").

**The single-site reading is refuted from inside the in vivo literature (mine).** At C0 = 1.4 nM and R = 1:

| K (nM) | complete depletion | x10 | x20 | x35 |
|---|---|---|---|---|
| 0.794 | +176.3% | -85.2% | -92.4% | -95.6% |
| 9 | +15.6% | -54.8% | -71.9% | -82.1% |
| 18.7 | +7.5% | -38.5% | -57.0% | -70.3% |
| 250 | +0.6% | -4.8% | -9.6% | -15.9% |

At the "bound" of 9 nM the single-site model predicts that the conscious-monkey challenge of Udo de Haes 2006 lowers
tracer binding by 72 to 82%. Nothing was seen. Held to the same 16% threshold, that experiment would require K at or
above 138 nM (20-fold) to 249 nM (35-fold); the conscious-rat 10-fold null would require 65 nM. So the model yields
"K at or above 9 nM" from one experiment and "K at or above 250 nM" from another, and no single K satisfies it
together with Hume's and the 30-fold rat result. The two-state form does:

| R | Kh 0.2 nM | Kh 0.4 nM | Kh 0.794 nM | Kh 1.55 nM |
|---|---|---|---|---|
| 0.10 | +9.6% / -1.3% | +8.4% / -2.3% | +6.8% / -3.7% | +5.0% / -5.2% |
| 0.20 | +21.2% / -2.9% | +18.4% / -5.1% | +14.6% / -7.9% | +10.5% / -10.9% |
| 0.30 | +35.6% / -4.9% | +30.4% / -8.4% | +23.7% / -12.8% | +16.6% / -17.3% |

(rise on COMPLETE depletion / fall at 35-fold). And the human depletions are not complete: in the one human study
found with a central measure (Carpenter 1998, PMID 9608574, five subjects, continuous lumbar CSF) tryptophan
depletion lowered CSF tryptophan 92% but CSF 5-HIAA only 24 to 40%, mean 31%. That is a metabolite in lumbar CSF, not
extracellular serotonin in cortex, and is the only such figure found. If serotonin itself fell by 30 to 50%, the
two-state model at R = 0.3 and Kh = 0.4 nM predicts a rise of +2.6% to +5.5% (mine), far inside a 9-16% test-retest
range; the single-site model at K = 0.794 nM would predict +24% to +47%.

**Answer 1.** The nulls measure displaceability of an antagonist tracer, in three small human studies with partial
depletion (one of them in medicated patients) and two rodent studies with larger depletions, with one rodent study
against. The implied bound is on the product of the competing share and its occupancy, under an assumed completeness.
It is a statement about receptor state and tracer pharmacology, not about K. Caution on my own side: Shalgunov 2019
(section 5.3.2 and its summing-up paragraph) reviews head-to-head agonist and antagonist tracer comparisons and judges
that most data do not DIRECTLY prove a separate agonist-preferring receptor pool in vivo, while granting that agonist
tracers are more sensitive to transmitter levels. So "two states in vivo" is the reading the field's authors give and
the one that fits every experiment above, and it is not itself a measured in vivo fraction.

## 2. What is behind GtoPdb's 0.2 to 0.794 nM

**GtoPdb itself could not be read today.** `www.guidetopharmacology.org/DATA/interactions.csv` redirected to
`/login.jsp` (reader, 27 December 2026 20:37 UTC), which is a refusal. **That is a change**: `CLAUDE.md:199-200` says
"The data downloads under `/DATA/` need no key". `scripts/fetch_raw_sources.sh:346` fetches that address and will fail
the same way. The REST API needs the owner's key, which this pass does not have. As the brief directs, the curators'
own publications were used instead: the curators' review (Barnes et al. 2021, Pharmacol Rev 73:310, PMID 33370241,
PMC7770494) was reached as an abstract only (full text refused by two routes, section 8), and its abstract carries no
affinity. So:

- **Which papers give pKi 9.7 and pKi 9.1: needs further sourcing.** The repository records that GtoPdb 2026.3.1
  cites six papers for the range, names two by PMID (9205951 and 10431754), and found that "none of GtoPdb's other
  five abstracts states a 5-HT Ki" (`item37g_pass_check_2026-11-28.md:190`). Nothing read today closes that.
- **Method and preparation, as far as the repository and today's abstracts establish them.** The preparation is the
  recombinant human receptor in CHO cell membranes: "five abstracts say CHO, the sixth (PMID 10431754) says
  "recombinant human" only" (`item37g_pass_check_2026-11-28.md:113-114`). The method in the one cited paper whose
  abstract states a serotonin Ki is competition against the AGONIST radioligand [3H]-8-OH-DPAT
  (`docs/references.bib:15729`), and ChEMBL's 18 human values are the same assay
  (`item37g_pass_check_2026-11-28.md:81`). For the papers behind 9.1 and 9.7 themselves the radioligand, the buffer,
  the presence of GTP and the temperature are "needs further sourcing".
- **What that assay measures.** Read today, abstracts only, all peer-reviewed journal articles:
  - Newman-Tancredi et al. 1992 (PMID 1386736; the Canterbury CHO line, human receptor): [3H]8-OH-DPAT sees one class
    of high-affinity sites, and that binding is inhibited by GTP.
  - Newman-Tancredi et al. 1998 (PMID 9550290; human receptor in CHO, 22 degrees C): an antagonist-type radioligand
    labels more sites than [3H]-8-OH-DPAT (1630 against 1023 fmol/mg; mine: 63% coupled); serotonin's competition
    curve is biphasic against the antagonist-type ligand and monophasic against the agonist; GppNHp moves serotonin's
    curve to the right; WAY 100,635 is insensitive to coupling.
  - Khawaja et al. 1997 (PMID 9048968; human receptor in CHO): the agonist radioligand labels about 53-61% of the
    sites [3H]WAY-100635 labels; agonist curves against the antagonist resolve into high- and low-affinity states.
  - Watson et al. 2000 (PMID 10882396; human receptor in HEK293, and rat cortex): in HEK the antagonist [3H]-MPPF
    labels 3 to 4 times the agonist's sites (mine: 25-33% coupled); in rat cortex only the high-affinity state was
    detectable.
  - Gozlan et al. 1995 (PMID 7720779) and Khawaja et al. 1995 (PMID 7760052), rat brain membranes: antagonist Bmax
    50-60% and 36% above the agonist's; guanine nucleotides remove agonist binding and shift agonist competition
    curves to the right.
  - Burnet et al. 1997 (PMID 9152998), POST-MORTEM HUMAN BRAIN: antagonist sites 60-70% more numerous than agonist
    sites, 165% more in cingulate (mine: 59-63% and 38% agonist-labelled).
  - Newman-Tancredi et al. 1997 (PMID 9225269; CHO): serotonin's functional potency shifts two-fold with the
    receptor-to-G-protein ratio, so even within one cell line the number depends on expression level.
  - Dalpiaz et al. 1996 (PMID 8891585; rat cortex, 0 to 35 degrees C): serotonin's affinity against [3H]8-OH-DPAT
    changes with temperature. The size of the change at 37 degrees C: needs further sourcing (abstract gives none).

**Answer 2.** GtoPdb's range is, on the evidence reachable, the Ki of serotonin from competition against an agonist
radioligand in membranes of CHO cells overexpressing the human receptor, with no GTP, at a temperature that is
unverified for the two range-setting papers and 22 degrees C in the one sister paper whose abstract states it. It is
the affinity of the G-protein-coupled high-affinity state. The range is also narrower than the literature it comes
from: a second curation of the same kind of assay runs 0.62 to 9.5 nM with median 1.55, and one of GtoPdb's own six
references gives 18.7 nM.

## 3. Conflict, or two quantities?

Two quantities. The binding assay holds the receptor in the coupled state and reports K at that state. The tracer
experiment reports how much of the whole receptor population, coupled or not, serotonin vacates or fills. They are
related by the coupled share R and by the completeness of the manipulation, neither of which is a constant: R is 25
to 33% in HEK cells, 53 to 63% in CHO, 59 to 74% in rat membranes, 38 to 63% in human post-mortem tissue (section 2;
shares mine from the published ratios), and is argued to be lower still in the living brain (Razakarivony 2021;
Colom 2021; Udo de Haes 2005, 2006). A relation that passes through a preparation-dependent share is not "a common
monotone transform across the populations compared" (`CLAUDE.md:37-38`), so the rule's second branch applies: "each
population takes its best evidence, the method is recorded on its row, and cross-method comparisons are marked
method-dependent" (`CLAUDE.md:39-41`). And for the comparison ACROSS receptors that the graph makes, the first branch
applies: the other receptors' affinities are in vitro binding ranges from the same database (37g: "elsewhere a learned
affinity is clamped to its own published range", `docs/preregistration.md:3283`), so HTR1A taking a number derived
from in vivo displacement would be the mixed-method case the rule forbids: "mixed methods put a false difference
between two nodes, which is itself a physiological error" (`CLAUDE.md:43-44`).

**Answer 3.** Not in conflict. The difference between 0.2-0.794 nM and "9 nM" is method-dependent and is recorded as
such; it is not read as physiology. The statement at `docs/item37_rulings_draft_2026-11-13.md:641-642` that the range
"lies wholly inside the region the depletion nulls contradict" does not hold once the nulls are read as what they
measure: at R = 0.2 a Kh of 0.794 nM gives +14.6% on complete depletion, and less on a partial one.

There is a real disagreement in the repository's material, and it is a different one: GtoPdb's range against other in
vitro values by the same method (ChEMBL's 0.62 to 9.5 nM, and 18.7 nM in a paper GtoPdb cites). That is a
between-laboratory spread of one method, which is exactly what a propagated spread is for.

## 4. Which is the better evidence for the affinity the graph needs

The graph needs serotonin's affinity at the human brain receptor at body temperature. Neither source measures it.

| | In vitro binding (GtoPdb, ChEMBL) | In vivo tracer nulls |
|---|---|---|
| Measures an affinity | yes, of the coupled state | no: a product of share and occupancy |
| Species | human sequence | human (partial depletion), rodent, monkey |
| Tissue | CHO or HEK membranes, not brain | living brain |
| Temperature | not 37 degrees C where stated (22); unverified for the range-setting papers | 37 |
| GTP, intact cell | absent, membranes | present |
| Needs the ambient concentration | no | yes (0.7 to 2.8 nM, "nearer a floor") |
| Needs the coupled share | no | yes (unmeasured in vivo) |
| Needs complete depletion | no | yes (not reached in humans) |
| Uniform with the other receptors' rows | yes | no |

**Answer 4.** They do not conflict, so the question of rank does not arise in the form asked; but if one must supply
the graph's K, it is the in vitro binding value, because it is the only one of the two that is an affinity, it is the
human sequence, and it is the method every other receptor row uses. Its known departures from "human brain at body
temperature" are recorded on the row and not corrected: the host cell (the coupled-state affinity itself was not shown
here to differ between CHO and brain; the share does), the temperature (direction suggested by Dalpiaz 1996, size
unsourced), and the missing GTP. The nulls stay in the record as in vivo evidence about receptor state. They should
not set, clamp or bound K.

One thing the in vitro value forces the owner to look at: at 1.4 nM ambient, Kh = 0.40 nM means the coupled receptors
are 78% occupied at rest and the headroom K/C0 is 0.29 (0.14 at 0.2 nM; 0.57 at 0.794; 1.11 at 1.55; 6.8 at 9.5;
mine). So the choice between ends still moves the node's headroom about 48-fold, and the owner's "22x" intuition
survives the dissolution of the dispute. That is the reason for propagating and not for learning.

## 5. Recommendation

**Fix at pKi 9.4 (0.40 nM), the midpoint of GtoPdb's range, and propagate the spread by reading the model at 0.2 nM
and at 9.5 nM.**

- Why that value: it is what "fixed at what their sources give" (9.191) yields under the same rule as every other
  receptor that carries a range, which is what the uniform-method rule asks ("where a better-sourced value exists for
  only a few populations, both are recorded and the uniform one is used", `CLAUDE.md:36-37`). ChEMBL's median of 1.55
  nM is recorded beside it. 37g does not say whether a midpoint is arithmetic or logarithmic
  (`item37g_pass_check_2026-11-28.md:155`); I name the logarithmic one (0.398 nM; arithmetic 0.497) because the range
  is stated in pKi, and whichever the other receptors use should be used here.
- Why those ends: 0.2 nM is GtoPdb's high-affinity end. 9.5 nM is the highest of ChEMBL's 18 human recombinant
  [3H]8-OH-DPAT values (`item37g_pass_check_2026-11-28.md:84`). It replaces 37g's 9 nM, which "has no source"
  (`item37g_pass_check_2026-11-28.md:156`), with a sourced number almost equal to it, so nothing built around the old
  clamp moves, and the label on the top end changes from "the null bound" to "the top of the in vitro spread".
  The 18.7 nM value exists and is outside this; whether the upper reading goes there is the owner's call.

**The three options, in the owner's terms.**

1. **Fix and propagate (recommended).** Cost: every HTR1A-dependent result is reported three times (centre and both
   ends), and where the ends disagree the result is reported as depending on an unsettled measurement and not as a
   finding. No parameter is spent, nothing is tuned to labels, and the 22x question the owner raised gets a direct
   answer in the output instead of being absorbed by training. What it gives up: the model cannot choose the end that
   fits best. Two recorded limits apply: the two ends bracket the node's headroom but not necessarily the
   predictions, a "screen, not a bound" (`docs/item37_rulings_draft_2026-11-13.md:610`); and the owner ruled
   against a two-build screen on 18 November as a gate for learning (`:615-618`). This is not that: it is one
   receptor's sourced spread carried through, which 37j's rule already asks for ("a spread bounds a learned parameter
   or is propagated and is not merely recorded", `docs/preregistration.md:3441`), and nothing waits on it.
2. **Fix with no spread.** Cost: the cheapest to run and to explain, and it would be the one place where the project
   states a single affinity for a receptor whose own database and a second curation disagree about it by more than
   ten-fold, on a node that 54 kept medication pairs act on directly and 213 more reach through the extracellular
   pool (`docs/item37_rulings_draft_2026-11-13.md:647-650`, measured on v5 on 18 November 2026). A committee member
   who knows 5-HT1A pharmacology can ask "why 0.4 and not 2" and the model would have no answer. It also settles a
   recorded disagreement between sources silently, which the curation rule asks not to do.
3. **Keep it learned inside 0.2 to 9 nM.** Cost: one parameter, which is small. The real cost is what it would mean.
   The clamp's top was justified as a bound from in vivo evidence, and this pass finds it is not one, so the parameter
   would be free across a 45-fold range whose upper part rests on a misreading. It is also not identifiable from
   labels: the labels see the node's response, which depends on K, on the ambient level and on the coupled share
   together, so a learned K would take up error from all three and from elsewhere, which is the owner's own ground in
   9.170 ("learning a measured value inside bounds would spend a parameter to move away from the measurement",
   `docs/open_decisions.md:301`). It would also keep HTR1A as the single exception to 9.191 among the affinities, for
   a reason that no longer stands.

**What follows for other rows if the owner accepts this reading (not acted on, the owner's to take one by one).**
- 37g's sentence "a depletion null where one exists" as a clamp, and its soft and hard branches, have HTR1A as their
  only biting member (`docs/preregistration.md:3274-3275`); with HTR1A's null read as not bounding K, that branch has
  no member for HTR1A. The 5-HT2A null (Talbot 2012; Yatham 2001) is the same kind of experiment with antagonist
  tracers and deserves the same question; it was not examined here.
- Decision 9.59's open question of how the calibrated regression would score a depletion study for a soft bound
  (`docs/preregistration.md:3646`) loses its only current use.
- D2 is different and is not touched by this: its bound is a measured positive occupancy with a tracer that does
  respond to depletion, "a different instrument" (`docs/item37_rulings_draft_2026-11-13.md:659`).
- `r8_choice_2026-12-03.md:37-38` says the clamp and "headroom at or above 6.4" "stand as" computed; under this
  reading the headroom floor of 6.4 no longer stands.

## 6. What would change this recommendation

- A measured in vivo coupled share for 5-HT1A in human or primate brain near 1 (none found; the field's reading is
  the opposite).
- The primaries behind pKi 9.1 and 9.7 turning out to be a different assay (for example a functional potency, or a
  different species) from the agonist-radioligand membrane binding assumed here.
- A sourced temperature correction for serotonin's affinity large enough to move 0.4 nM by an order of magnitude.
- An agonist-tracer study in humans quantifying baseline occupancy of the coupled state. The cat study with the
  agonist tracer [18F]F13640 (Colom 2021) found binding 55 to 60% lower after a modest serotonin release in
  hippocampus, cingulate and raphe. As a rough check (mine, cross-species and model-dependent, not relied on): a
  three-fold rise from 1.4 nM lowers the free coupled share by 56% at Kh = 0.794 nM and by 21% at Kh = 9 nM, so that
  result sits more easily with a nanomolar or sub-nanomolar Kh than with 9 nM.

## 7. Method-dependence note, for the row

Proposed wording for HTR1A's row, whichever option is ruled: "Affinity for serotonin: in vitro, competition against
an agonist radioligand at the recombinant human receptor in CHO membranes (coupled, agonist-high-affinity state; no
GTP; not at 37 degrees C). GtoPdb 2026.3.1 range 0.2 to 0.794 nM; ChEMBL, 18 human values by the same assay, 0.62 to
9.5 nM, median 1.55; one GtoPdb-cited paper 18.7 nM. The in vivo antagonist-tracer nulls (Rabiner 2002; Udo de Haes
2002, 2005, 2006; Praschak-Rieder 2004; Maeda 2001; Rice 2001; against: Zimmer 2003; small effects: Hume 2001) are
method-dependent evidence about the share of receptors in the coupled state and are not read as a bound on this
affinity (`htr1a_affinity_dispute_2026-12-27.md`)."

## 8. Gaps, refusals and what was tried

| Item | State | Routes tried |
|---|---|---|
| GtoPdb's six references for the range, and which give 9.1 and 9.7 | **Not identified. Needs further sourcing.** | GtoPdb `/DATA/interactions.csv`: login redirect (refusal). REST API: needs the owner's key. Curators' review Barnes 2021: abstract only. Repository: names two of six PMIDs. Next: the owner's key against the REST API, as `CLAUDE.md:191-200` provides. |
| Full text of Paterson 2010 (PMC3023404), the standard review of exactly these experiments | Not read | PubMed connector ("PMC sent no full text"); Europe PMC REST fullTextXML HTTP 500 three times (20:38:13, 20:38:56, 20:43:00; transient by the rule, to retry); PMC page (a check that the visitor is human: refusal); Europe PMC rendered PDF (robots: refusal). Not open access (Europe PMC `isOpenAccess` "N"), so the Consensus route is closed to it. Its content was reached through three later open-access reviews that summarise and extend it. |
| Full texts of Newman-Tancredi 1992 (PMC1132885), Watson 2000 (PMC1572157), Barnes 2021 (PMC7770494) | Not read | PubMed connector (no full text); Europe PMC REST HTTP 500 (twice or three times each; to retry) |
| Full texts of every depletion and challenge study (Rabiner 2002, Udo de Haes 2002/2005/2006, Praschak-Rieder 2004, Maeda 2001, Rice 2001, Hume 2001, Zimmer 2003, Bantick 2004) | Abstracts only | No PMC copy listed by the PubMed id converter for those checked (11848705, 11682251, 12960198, 11400181); publishers' pages not tried. So: number of subjects depleted in Rabiner 2002, sizes of the rodent depletions, and regional detail remain unread, as on 28 November. |
| Serotonin's low-affinity-state Ki at the human receptor | Needs further sourcing | Abstracts of Khawaja 1997, Newman-Tancredi 1998 and Watson 2000 report biphasic curves and give no values |
| Size of the temperature effect on serotonin's affinity | Needs further sourcing | Dalpiaz 1996 abstract only |
| Extracellular serotonin in human brain under tryptophan depletion | Not found | One PubMed search; Carpenter 1998 (CSF 5-HIAA) is the nearest. A second source to try: rodent microdialysis under tryptophan depletion. |
| In vivo coupled share of 5-HT1A | No measurement found; authors' inference only | Shalgunov 2019 reviews why it is unproven |
| Licences of Finnema 2015 and Yokoyama 2016 | **Unverified** | Crossref record holds no licence entry (saved); PMC page refused. For the owner or an Opus step: https://doi.org/10.1007/s00213-015-3938-6 and https://doi.org/10.1093/ijnp/pyw079 |
| A PMID recalled from memory | Wrong, discarded | 15050866 was not Praschak-Rieder 2004; the right record (15476688) came from a search. Nothing was taken from the wrong one. |

No preprint was used. Every work cited is a journal article in a peer-reviewed journal; Finnema 2015, Shalgunov
2019, Razakarivony 2021 and Colom, Vidal and Zimmer 2019 are reviews and are used for what their authors conclude
and for pointers to primaries, with the primaries read as abstracts beside them. Second sources: each central claim
rests on more than one independent group (coupled-state labelling: Paris/Gozlan, Wyeth/Khawaja, Servier/Newman-
Tancredi, SmithKline/Watson, Oxford/Burnet; in vivo insensitivity: Hammersmith, Groningen with Hamamatsu, Toronto,
Chiba, Brookhaven), with Lyon (Zimmer) both dissenting on depletion in the anaesthetised rat and agreeing on the
two-state reading.

## 9. Sources read and saved copies

All under `data/raw/public_pages/fable_2026-12-27/htr1a/pages/`. Read 27 December 2026.

| Saved file | What it is | SHA-256 |
|---|---|---|
| `pubmed_connector_metadata_batch0.json` | PubMed abstracts: 20664611, 22577236, 29730825, 1386736, 9225269, 9550290 | e256b2bab2491dd9449c1738350398e9eacf330c456080037eb62e64ff9f1465 |
| `pubmed_connector_metadata_batch1.json` | PubMed abstracts: 8158133, 15827572, 14985704, 15358978, 9048968, 9152998, 7606435, 7760052, 7720779, 8788530, 8891585, 12020683, 9430429, 11400181, 12960198 | a192bbae86004752b42cb6636c883a2c2d03a27a6ef10fe5f667e73bc0f3e34d |
| `pubmed_connector_metadata_batch2.json` | PubMed abstracts: 10882396, 33370241, 11848705, 12960198, 22730164, 18727636 | ab53f32c23edfd145d74939c0198cde40631748f287c6aa6258b9d702384584f |
| `pubmed_connector_metadata_batch3.json` | PubMed abstracts: 9608574, 16237679, 12211089, 11252023, 15476688, 11682251 | b10fe736927018df7b3f986c5897beda74de9225ac7357302fa69a7d3f73340a |
| `pubmed_connector_fulltext_PMC4600473.txt` | Finnema 2015, full text, doi 10.1007/s00213-015-3938-6 | c0d46e953b358330a47d8e769d52ade4c4ae0a1d94d5c44f25c0fc4738652153 |
| `pubmed_connector_fulltext_PMC7791062.txt` | Razakarivony 2021, full text, doi 10.1038/s41398-020-01119-3 (CC BY 4.0 per Crossref vor entry) | 6f83fec097cc79cac98c731f6f847e47b0ba2fee970e400c3c2297539b8ee67b |
| `pubmed_connector_fulltext_PMC7982540.txt` | Colom 2021, full text, doi 10.3389/fnins.2021.622423 (CC BY 4.0 per Crossref vor entry) | b9af053f05fb9e6246761f48ef7a0029e291229965967df8926e79978a23617c |
| `pubmed_connector_fulltext_PMC6587759.txt` | Shalgunov 2019, full text, doi 10.1002/med.21552 (CC BY 4.0 per Crossref vor entry) | 2bb9a45eb207fa7156b9910bc0b52d1e2bd7e1867fece30c1d635a94d89d6805 |
| `pubmed_connector_fulltext_PMC6813225.txt` | Colom, Vidal, Zimmer 2019, full text, doi 10.3389/fnmol.2019.00255 (CC BY 4.0 per Crossref vor entry); saved, not relied on | 9e81a3d63727e40f5e8679217a5001b4e6fd39132b8ed6d27f0e1b3cc0b90294 |
| `pubmed_connector_fulltext_PMC5203761.txt` | Yokoyama 2016, full text, doi 10.1093/ijnp/pyw079; saved, not relied on | 7627073db3a3a38779de7c30d7b67ab3729748cf18f0d31a0bb04fd779c1ca88 |
| `bc3802f7aa2bf283.txt` | Europe PMC core record, PMC3023404 (not open access) | bc3802f7aa2bf28326e0f34c61a3a8678ce039276156049a98adaac2d460a70e |
| `3b1bfb44da46b090.txt`, `3ff55e4acc854f2f.txt` | Europe PMC search result pages | in each file's `.json` sidecar |
| `dc2a5fdf3a639e09.txt`, `384fe62677d68836.txt`, `aa9d65f25a97cd2d.txt`, `b09033b31d77bbaa.txt`, `f9707d1e864998b1.txt`, `bf029787b6bec7c7.txt` | Crossref records (licence entries) | first four and last two in the progress log, step 8; `b09033b3...` b09033b31d77bbaa99da37ad9c6f2acb5e576a940b16b75355d1d5d2e97d8a06 |

The SHA-256 of each `pubmed_connector_fulltext_*.txt` is of the file as saved (a header of title, DOI, PMID, PMCID
and route, then the abstract and full text as the connector returned them).

## Entries owed in docs/references.bib

Not added (the brief; and building an entry runs on Opus, fields from PubMed confirmed against Europe PMC, which was
not done here). Already in the file and reused: `rabiner2002way100635database`, `udodehaes2002mppftryptophan`,
`praschakrieder2004mppftryptophan`, `maeda2001way100635serotonin`, the Rice 2001 entry, `zimmer2003mppfdepletion`,
the Newman-Tancredi 1997 entry (PMID 9205951). `hume2001effect` (`docs/references.bib:20468`).

Owed, with what this pass held of each:

| Work | PMID | DOI | Held |
|---|---|---|---|
| Udo de Haes et al. 2006, Synapse 59(1):18-26 | 16237679 | 10.1002/syn.20209 | abstract only |
| Udo de Haes et al. 2005, Neuropsychopharmacology 30(9):1624-31 | 15827572 | 10.1038/sj.npp.1300721 | abstract only |
| Bantick et al. 2004, Neuropsychopharmacology 29(5):847-59 | 14985704 | 10.1038/sj.npp.1300390 | abstract only |
| Carpenter et al. 1998, Neuropsychopharmacology 19(1):26-35 | 9608574 | 10.1016/S0893-133X(97)00198-X | abstract only |
| Gozlan et al. 1995, Eur J Pharmacol 288(2):173-86 | 7720779 | 10.1016/0922-4106(95)90192-2 | abstract only |
| Khawaja et al. 1995, J Neurochem 64(6):2716-26 | 7760052 | 10.1046/j.1471-4159.1995.64062716.x | abstract only |
| Khawaja et al. 1997, Life Sci 60(9):653-65 | 9048968 | 10.1016/s0024-3205(96)00701-1 | abstract only |
| Burnet et al. 1997, Neurochem Int 30(6):565-74 | 9152998 | 10.1016/s0197-0186(96)00124-6 | abstract only |
| Watson et al. 2000, Br J Pharmacol 130(5):1108-14 | 10882396 | 10.1038/sj.bjp.0703394 | abstract only (PMC1572157 gave no full text) |
| Newman-Tancredi et al. 1998, Naunyn-Schmiedeberg's Arch Pharmacol 357(3):205-17 | 9550290 | 10.1007/pl00005159 | abstract only |
| Newman-Tancredi, Wootton, Strange 1992, Biochem J 285(Pt 3):933-8 | 1386736 | 10.1042/bj2850933 | abstract only (PMC1132885 gave no full text) |
| Newman-Tancredi et al. 1997, Neuropharmacology 36(4-5):451-9 | 9225269 | 10.1016/s0028-3908(97)00022-1 | abstract only |
| Dalpiaz et al. 1996, Eur J Pharmacol 312(1):107-14 | 8891585 | 10.1016/0014-2999(96)00429-3 | abstract only |
| Nenonene et al. 1994, J Neurochem 62(5):1822-34 | 8158133 | 10.1046/j.1471-4159.1994.62051822.x | abstract only |
| Pinborg et al. 2012, Synapse 66(10):880-4 | 22730164 | 10.1002/syn.21579 | abstract only |
| Paterson et al. 2010, J Cereb Blood Flow Metab 30(10):1682-706 | 20664611 | 10.1038/jcbfm.2010.104 | abstract only (full text refused, section 8) |
| Barnes et al. 2021, Pharmacol Rev 73(1):310-520 | 33370241 | 10.1124/pr.118.015552 | abstract only (full text refused) |
| Finnema et al. 2015, Psychopharmacology (volume and pages not read here) | 25921033 | 10.1007/s00213-015-3938-6 | full text, PubMed connector, PMC4600473; licence unverified |
| Shalgunov et al. 2019, Med Res Rev (volume and pages not read here) | 30450619 | 10.1002/med.21552 | full text, PubMed connector, PMC6587759; CC BY 4.0 (Crossref vor) |
| Razakarivony, Newman-Tancredi, Zimmer 2021, Transl Psychiatry (volume and pages not read here) | 33414418 | 10.1038/s41398-020-01119-3 | full text, PubMed connector, PMC7791062; CC BY 4.0 (Crossref vor) |
| Colom et al. 2021, Front Neurosci (volume and pages not read here) | 33762906 | 10.3389/fnins.2021.622423 | full text, PubMed connector, PMC7982540; CC BY 4.0 (Crossref vor) |

Citation fields above are as PubMed's records gave them through the connector (saved batches); none was confirmed
against Europe PMC, which the bib convention asks for.
