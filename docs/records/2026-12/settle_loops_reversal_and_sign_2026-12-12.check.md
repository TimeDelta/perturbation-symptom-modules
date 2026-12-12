<!-- A record: corrected by a dated addition, not by an edit. -->

# Substance check of `settle_loops_reversal_and_sign_2026-12-12.md` (pass SETTLE-LOOPS)

**12 December 2026.** Research, run on Fable 5.2 (`claude-fable-5-2`). An independent attempt to refute each
conclusion of the record: whether each source supports what it is cited for when read in context, whether measured,
inferred and open statements are kept apart, which sources should have been tried, and whether each proposal follows
`CLAUDE.md`'s modelling and source rules. Quotation wording, identifiers and references are the mechanical check's
(Opus) and are not repeated here. This check edited nothing but this file and its progress log
(`settle_loops_reversal_and_sign_2026-12-12.check.progress.md`).

**What was re-read.** In the pass's saved copies: Park et al. 2016 (full text), Novak and Tyson 2008 (full text),
Fornasiero et al. 2018, Savtchenko et al. 2015 and Wallimann et al. 2011 (full texts, the passages cited), Walker et
al. 2010 (full text, the passages cited), and the abstracts of Fernstrom and Fernstrom 2007, Reed et al. 2010, Badawy
and Williams 1982, Quinsey et al. 1998, Wu et al. 2001, Wu et al. 2007, Richerson and Wu 2003, Petroff et al. 1996,
Burris et al. 2002, Li et al. 2012, Machler et al. 2016, Kaila et al. 2014, Schwanhausser et al. 2011. In the
repository: the encoder's header, `membrane_potential.py`, decision 9.112's sentence on the driving forces, the
pass's scripts and outputs. New, by this check, through the PubMed connector (abstracts only; according to PubMed):
Heja et al. 2009 ([10.1371/journal.pone.0007153](https://doi.org/10.1371/journal.pone.0007153)), Heja et al. 2012
([10.1186/1741-7007-10-26](https://doi.org/10.1186/1741-7007-10-26)), Kersante et al. 2013
([10.1113/jphysiol.2012.246298](https://doi.org/10.1113/jphysiol.2012.246298)), Walker et al. 2012
([10.1371/journal.pbio.1001341](https://doi.org/10.1371/journal.pbio.1001341)). Numerical tests of this check are in
the scratchpad, `CHECK-SETTLE-LOOPS/scope_checks.py` with its output (path in the progress log); their numbers are
test values, not physiology. No licence was verified and no bib entry built.

**The graph.** Nothing here is a measurement on a v5 graph; none exists on this machine. The record's counts are on
Human-GEM v2.1.1 alone and its v0.4 statements are history, as it says each time. That handling was checked and holds.

## 1. Verdict in brief

| Question | The record's conclusion | After this check |
| --- | --- | --- |
| Q2, A1 | confirmed for complete losses, sized as 1 - C, narrowed for partial losses | **Stands.** The mathematics was redone by hand and agrees; one supporting inference at tyrosine hydroxylase is weaker than written (N2), and the isozyme reading inside L2 and L3 is not physiology for cell-class-specific isozymes (N6). |
| Q21, C1 to C3 | C1 narrowed to negative rings of three or more nodes, "usual direction" over-calling; C2 stands; C3 re-aimed | **The three derived results are right for the objects they are stated for, and do not carry to the graph as written (B2).** The rate inference rests on a median that does not describe the proteins in feedback loops (B3). C2 and the re-aiming of C3 stand. |
| Q6, A3 | confirmed, narrowed to near-equilibrium steps and carriers; GABA transporter the new case, on SLC6A1 | **Confirmed as physiology. The narrowing is over-stated for gene losses and rests partly on a textbook figure its source rejects (B4). The gene statement is contradicted by a source the pass read (B1).** |
| Q5, A2 | confirmed; four sourced instances; substrate inhibition representable by two edges | **Stands**, with the "exact law" claim narrowed to one of two laws (N3) and the chloride margin not yet the physiological one (N5). |

## 2. Blocking findings

### B1. "None read names GAT-3 (SLC6A11) for it" is contradicted by a source the pass read, and by two more

Section 4.3 (c), option V2 and owner question 3 say the sources name GAT-1 alone for reversal. Savtchenko et al.
2015, read in full by the pass, says in its introduction that "astroglial release of GABA through GAT-3 has been
suggested" (its references 18 to 20) and in its discussion that "GABA transporters in neurons and astrocytes operate
close to their equilibrium potential and therefore can reverse with depolarization". Two of those references, read
by this check as abstracts, name the glial carriers directly: "GABA release through reversal of glial GABA
transporters" (Heja et al. 2009) and GABA "released from astrocytes by the reverse action of glial GABA transporter
(GAT) subtypes GAT-2 or GAT-3" (Heja et al. 2012; rat hippocampus, one laboratory). The third, Kersante et al. 2013,
shows GAT-3 taking GABA up during potassium-evoked activity in vivo, which is evidence against release in that
condition and belongs beside the other two.

Two further points on the same statement:

- Wu, Wang and Richerson 2001, the one source for reversal under vigabatrin, does not name GAT-1 in the abstract the
  pass read. It says "the GABA transporter" and names the antagonist SKF-89976a. GAT-1 is named by Wu et al. 2007 and
  by Savtchenko. That the 2001 carrier is GAT-1 is an inference from the antagonist's selectivity, which no source
  read states.
- The same abstract gives conditions the record leaves out and the owner would want for question 3: the leak current
  "increased slowly over 4 d of treatment with 100 microm vigabatrin", and "In untreated cells, carrier-mediated GABA
  efflux did not occur spontaneously".

**Why blocking.** Question 3 asks the owner to rule "On SLC6A1 alone, as the sources name?". Under "No gene is chosen
by analogy" the answer turns on exactly which carrier a source names for which step. The accurate statement is:
GAT-1 is named for reversal by one laboratory (Wu 2007) and for near-equilibrium operation by two; reversal under a
transaminase inhibitor is shown for an unnamed carrier blocked by SKF-89976a (Wu 2001); GAT-2 or GAT-3 is named for
reversal in astrocytes, triggered by glutamate uptake, by a third laboratory (Heja 2009, 2012), with Kersante 2013
against release during evoked activity. No source read names GAT-3 for reversal under vigabatrin. V2's flag
correction would act on every gene in the two reactions' rules; that is a property of the reaction and not a gene
choice, but the record should say so, since the sourced reversal conditions differ by carrier.

### B2. Section 3.1's results are stated for isolated loops and single rings; the graph has neither, and option R1's test is not valid as worded

The three derivations are correct (recomputed: the two-node trace and determinant, the parity argument, sec(pi/n)^n,
and K8's four bounds). What does not follow is their use:

1. **"Every reaction-substrate and reaction-product loop of section 2 is such a loop: 15,592 and 4,961 of them."**
   Each is a two-node loop taken alone, but they share nodes (the record's own count: a median of 3 and up to 79
   consumers per pool, and reactions with several substrates), and loops that share nodes form longer cycles. Two
   pools that are both substrates of two reactions give the cycle pool A, reaction 1, pool B, reaction 2, pool A, with
   signs +, -, +, -: a positive four-node cycle built only from reaction-substrate loops. Test T2: that wiring has a
   real unstable mode once edge weights pass about 2. Test T4: three reactions each sharing a substrate with the next
   show oscillatory instability, and the verdict changes with the rates, with no edge other than the two-node loops.
   So the two counts cannot be read as loops exempt from C1, and the solver remark ("always the iteration's own") holds
   only for a loop that shares no node, which the counts show is rare.
2. **R1's criterion.** "List every negative cycle of three or more nodes with its loop-gain product ... against
   sec(pi/n)^n ... If no cycle passes its bound, C1 is empty." The secant bound is for one ring. Test T3: two
   three-node negative rings through shared nodes are unstable at a gain of 5 each, ten at a gain of 1 each, all below
   8. A per-cycle list is also not computable on a graph of this size (simple cycles grow combinatorially). The valid
   measurement is the one item 40 (4) already names, the spectrum of D (J - I), taken on the strongly connected
   components at equal rates and at rate sets drawn from sourced ranges.
3. **"Its usual direction given."** The record's K4 test reports 701 changed verdicts of 20,000 and not their
   direction. Re-run with the same settings (T1): 527 were stable at equal rates and unstable at random rates, 166
   the reverse. So in generic three-node systems the commoner error of an equal-rate test is to miss an instability
   that unequal rates produce, the opposite of the ring result. The record says the opposite error "needs a
   structure that is not a single ring"; its own test shows such structures are the majority of the cases where rates
   matter. Section 0's sentence and R2's wording ("for a ring, equal rates over-call oscillation") are true of a ring
   and would mislead as a disclosure about the graph.

**Why blocking.** R1, R2 and R6 are options put to the owner, and R1 is described as engineering to run on v5. Built
as worded it would report "no cycle passes its bound" for systems that are unstable. What survives: rates cannot move
a fold or change the parity of unstable directions (result 2), a positive ring's threshold is 1 at any rates, and an
isolated two-node negative loop cannot oscillate.

### B3. "A three-node transcriptional ring's threshold is in the thousands" rests on a median that does not describe loop proteins, against a sentence the pass read

Sections 3.2 and 3.5 put a transcriptional loop's rates at mRNA hours and protein days (8.12 days, the median of the
mouse brain proteome in Fornasiero et al. 2018; lifetime there is half-life, checked) and conclude that the body's
threshold for such a ring "is in the thousands". Novak and Tyson 2008, in the full text the pass read and logged
(progress log step 14) but did not use, say the reverse of that assumption for loops that oscillate: "in order for
the negative feedback loop to oscillate, the time scale for protein degradation must be < 10 min", and that the
turnover rates of mRNA and protein "must be properly balanced". The record's own list of the body's oscillators
(clock, NF-kB with IkB, p53 with Mdm2) is of proteins whose turnover is fast; none was sourced for its half-life.
Applying the proteome median to them builds the damping in. The body's clock does oscillate, which the record
attributes to delay and cooperativity; that is consistent, but it means the "thousands" figure says nothing about
the loops where rates matter.

**Why blocking.** Option R3 would set protein-abundance nodes to "days" by relation type in the stability test. For
the loops C1 is about, that is the less physiological choice and it would be made without the justification the
modelling rule asks for. R3 as worded already concedes "a metabolite is not one rate class"; the same holds for
proteins and should be said, with the Novak and Tyson sentence. Also: the ratio 27 divides a brain in vivo protein
half-life by an mRNA half-life from dividing embryonic stem cells; Schwanhausser et al. 2011 measured both in one
cell system, and its full text was not read.

### B4. Reversal: "far-from-equilibrium steps do not reverse at any exposure" is an inference with three gaps, stated in section 0 as what physiology says

1. **The bound is a medication bound; the study's perturbations include complete gene losses.** Section 4.2 argues
   that no therapeutic exposure read raises a pool more than twofold, so a step past about 5 kJ/mol cannot reverse.
   The record's own label genes include PAH, ABAT and ALDH5A1, whose losses are inborn errors with pool changes the
   record did not source; the Fernstrom abstract it read speaks of "high concentrations of Phe" in phenylketonuria.
   No source was read for the size of pool changes under gene loss, so for those perturbations the claim is not
   settled, not negative.
2. **"Substrate held" is an assumption.** A reversal can also come from the substrate falling. The stronger argument,
   which the record does not make, is about size: with the substrate gone the reverse flux is at most rho times the
   product's fold change times the resting forward flux, so at -13 kJ/mol even a 20-fold product rise takes the node
   only to about -1.13. On that argument the floor costs little for strongly forward-driven steps under any
   perturbation, and costs something real in the band the source measured for pyruvate kinase (2 to 20 per cent back
   flux). That is a derivation this check did by hand; it should be written out and checked in the record if relied
   on.
3. **The near-equilibrium row is not a measurement.** Section 4.2 lists, under "Measured", a drop of 0.3 kJ/mol as "a
   forward-to-backward flux ratio of roughly 10 to 9", and builds the slopes "9 and -8" on it. In Park et al. that
   figure is the textbook value the paper argues against: "the actual situation in cells is different from the
   current textbook description", the measured drop over the six reactions being "at least 6-fold higher", "with only
   the triose phosphate isomerase step having a drop less than 2 kJ/mol in all organisms". The paper's point in the
   sentence quoted in 2.2 is that several reversible glycolytic steps are forward-driven enough "to exert
   physiologically significant flux control". So the source supports "near-equilibrium steps exist and flip" (the
   gluconeogenesis sentence, malate dehydrogenase in yeast) and narrows how many steps are that close.
4. **"The far-from-equilibrium majority"** (4.4) has no source. Park gives no fraction, and 5,668 of 12,748 Human-GEM
   reactions carry the reversible flag.

**Why blocking.** Owner question 2 is framed on "the sign change is confined to near-equilibrium steps". The
supported statement is narrower: under medications at therapeutic exposure no sourced pool change reverses a step
past a few kJ/mol; under complete gene losses it is not sourced; the three test systems are cultured cells, none
brain.

## 3. Non-blocking findings

- **N1. A model result is filed under "Measured" (3.2, 3.3).** In Walker et al. 2010 the sentence that the pulses
  "occur in response to a constant level of CRH drive" describes the paper's simulations, and the interval "between
  47.2 and 54.6 min" is cited there from Windle et al. 1998, not measured in it. The measurement exists: constant CRH
  infusion produces ultradian oscillations in the rat, and the response "becomes disrupted for higher levels of CRH"
  (Walker et al. 2012, abstract, read by this check). The second clause matters for C3: the loop leaves its
  oscillating regime with the level of drive.
- **N2. Tyrosine hydroxylase is used two ways from one abstract.** Section 2.2 takes Fernstrom and Fernstrom 2007 to
  show the slope to tyrosine "is not small"; section 5.4 takes Reed et al. to put rest "near the flat top, where the
  slope is near zero". The Fernstrom abstract carries the reconciling condition, left out: the tyrosine effect is "an
  effect exclusive to actively firing neurons". Also, by the record's own formula a larger e lowers C; "C is not
  small" at this step rests on "rate-limiting" and on the enzyme's small share of tyrosine, not on e.
- **N3. K7's "substrate-inhibition law exactly" is exact by construction.** The script's "exact" curve is
  S/(K + S) times Ki/(Ki + S), the product of the two edge maps themselves. The classical law, S/(K + S + S^2/Ki),
  differs by a term S K/Ki in the denominator (12.5 per cent of the linear coefficient at the test values). The
  qualitative result (two opposing edges give a dependence that turns, at sqrt(K Ki) in both forms) stands. Which
  form tyrosine hydroxylase follows is not sourced: Quinsey et al. say only "consistent with a model in which
  substrate inhibition acts through an allosteric mechanism". S4 should say "exact for two independent sites".
- **N4. The model side of Q2 is not sized.** "This coefficient is exactly what the encoder's loop computes" is true of
  the form. The encoder's weights are relation gains divided by in-degree (its header), which amounts to equal shares
  among a pool's consumers. The consumer counts of 2.1 are therefore the built model's implied shares, and the
  record could have given the built C per named reaction; it gives only the physiological range.
- **N5. The chloride margin (5.2, S3).** The module's constants give 11.2 mV (reported E_Cl) or 11.1 mV (computed),
  not 11.3; the figure is 9.112's. More important for the closest-to-physiology rule: the module has no bicarbonate
  term, and the reversal potential of a GABA_A current is generally taken to lie positive of E_Cl because the channel
  also passes bicarbonate. This check read no source for that; Kaila et al. 2014 (full text, PMC4294553) and Farrant
  and Kaila 2007 are the ones to try. If it holds, the sign of 5.2 turns closer to rest than the record sizes it.
- **N6. Isozymes inside L2 and L3.** Both options keep "an isozyme rule stays a partial loss". Human-GEM's "or" rules
  join isozymes across tissues; where one isozyme is the only one a cell class expresses, its loss there is complete.
  The record's own table has the candidates (TPH1 or TPH2, GAD1 or GAD2) and says isozymes were "Not examined". The
  options should carry that limit, since a clamp read from the gene rule alone would be the numerical choice.
- **N7. One-source directions (4.3 (d)).** Marked as such by the record, correctly. Sources to try before V5 is
  queued: an opposing account of the lactate shuttle; and the pass's own `genes_enzymes.txt` shows further reversible
  reactions whose nominal direction is a candidate for the same question (glutamate dehydrogenase `MAR03802` written
  towards glutamate; the aspartate aminotransferases). Wallimann's sentence does support the direction given for the
  mitochondrial isoform.
- **N8. Bistability and oscillation "at the labels' exposures" (3.3, 3.4).** "No source read shows" is accurate and
  the search was narrow: six works, none on an endocrine axis other than the adrenal one. Not tried, and within a
  label set of this kind: the gonadal axis (pulsatile release and the mid-cycle surge), pulsatile insulin and growth
  hormone, and the depolarisation block of dopamine neurons reported under chronic antipsychotic treatment, which is
  a membrane case the claim excludes but a state change at therapeutic exposure. These are from general knowledge,
  unsourced here, and are named as searches owed, not as findings.
- **N9. Failed sources.** Thron 1991 was "searched and not found in Europe PMC" and no second index was tried
  (`CLAUDE.md`, "A failed source is not a finished search"); Crossref and OpenAlex hold mathematical-biology journals
  Europe PMC does not. Nothing rests on it, the bound being derived. Section 1 says the connector "returned the first
  two" of four full texts and accounts for the third; the outcome for Kacser and Burns (PMC1214416) is not stated.
  The Small and Kacser full texts were not sought by a second route; K1 stands in for them and was re-derived here.
- **N10. Smaller points.** Novak and Tyson's two-component statement is for their model without self-activation; it
  holds in the encoder only while no node has a positive self-loop. rho at -25 kJ/mol is 0.00006, written 0.0001.
  Li et al. 2012 gives no concentration, as the record says. Petroff et al. measured total tissue GABA against
  nonepileptic subjects, as the record says.

## 4. What was attacked and held

- **K1 to K3 and the table of 2.2**, recomputed by hand. In addition, the product law of L3 with a linear pool gives
  y = x / (1 + e d (1 + x)), which is K1's curve C x / (1 + (1 - C) x) exactly; so "right in curvature" for L3 is
  derivable, not only asserted.
- **A1 for complete losses**: the additive input cannot reach -1 while the substrate rises; 9.167's edge map does not
  change that.
- **Result 2 of 3.1** (parity and folds are rate-free) and the positive-ring threshold.
- **5.1**: the sign of a partial agonist's effect is sign(eps - E0) (re-derived), and an additive fixed-sign entry
  edge cannot carry a sign that depends on another node's state. Burris et al. and Rollema et al. support the uses
  made of them; the record's same-company note on Burris and Kikuchi is right.
- **5.2** as a statement about the registered construction (modulo N5).
- **5.3**: Savtchenko et al. do give the tiagabine consequence as the reason the question matters, as a conditional.
- **4.3 (a), (b)** defer to 9.127 and add only flags read on the pinned file.
- **The handling of graphs and history**, the three kinds of statement (apart from N1 and B4.3), the one-source
  marks, and the pairing of the supplement review (work 5) with independent sources.

## 5. Rules of `CLAUDE.md`

- **Closest to physiology.** L3 with L4 and V5 with V4 are named as closest and the cheaper options are named as
  cheaper; that is the rule's form. Exceptions: R3 (B3), the isozyme reading in L2 and L3 (N6), and S3's margin (N5).
- **One method across populations.** Respected in R4 and S2 as written. The 27 ratio (B3) compares two quantities
  from two cell systems; it is an order of magnitude and is used as one.
- **No gene by analogy.** S4 is conditioned on a source naming the enzyme. V1 and question 3 need B1's correction
  before a gene is ruled on.
- **Specifying, not learning.** No option adds a learned parameter; checked option by option.
- **Sources.** No preprint is relied on. Reviews are marked. The word the owner asked to be avoided appears in the
  record only inside two file names. Licences and bib entries are owed to Opus, as the record says.

## 6. Status

Finished on 12 December 2026. Four blocking findings (B1 to B4) and ten non-blocking (N1 to N10). Under the record's
header rule, corrections go in as dated additions.
