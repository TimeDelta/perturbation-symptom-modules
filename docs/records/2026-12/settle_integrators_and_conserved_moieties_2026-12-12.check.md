<!-- A record: corrected by a dated addition, not by an edit. -->

# Check of substance: settle_integrators_and_conserved_moieties_2026-12-12.md (pass SETTLE-INTEGRATORS)

Independent check of 12 December 2026, on Fable (`claude-fable-5-2`) throughout; no fallback occurred and no reply
was stopped. It tries to refute each conclusion of the record. It edits nothing but this file and its progress log
(`settle_integrators_and_conserved_moieties_2026-12-12.check.progress.md`). Identifiers and word-for-word quotation
were checked by the mechanical round (`...mech.progress.md`, Opus) and are not repeated; this check reads the
sources in context and judges support.

**What was re-read.** The saved copies in the pass folder
(`.../scratchpad/fable_queue_1212/SETTLE-INTEGRATORS_pages/`): the abstracts of Czachura and Rasmussen 2000, Le Poul
et al. 1995, both Szabo and Blier 2001 papers, Hengen 2013, Slomowitz 2015, Sharma 1975, the four Petroff and Mattson
reports, Leinekugel 1992, Conzelmann and Sandhoff 1983, Aberg 1992, Vitvitsky 2024, Dominiak 2022 (hand extract),
Zhu 2015, Hofmeyr 1986, Yi 2000, Qian 2018, Ni 2009, Aoki 2019, O'Leary 2014, Crabtree 2008; the full texts of
Karin 2020, Ma 2009, Liu 2018 and Harrison and May 2009 around each quotation. Repository: row 9.167, the
analysis's A13, B3 and C5, the timescale record's rows and keys, the 5 December receptor record. K1 to K4 were
re-derived by hand.

**What was newly read (abstracts only, Europe PMC REST through `experiments/read_public_page.py`, saves in
`.../scratchpad/fable_queue_1212/CHECK-SETTLE-INTEGRATORS/pages/`).** Five searches for second sources where a
conclusion rested on one source or on none. They are named where used below; none has a `docs/references.bib`
entry and each needs a full read before anything rests on it.

**Nothing here is measured on any graph.**

---

## 1. Blocking findings (the record should carry a dated correction before it is relied on or put to the owner)

### B1. The stress-axis row misstates its source: in Karin et al. 2020 cortisol does not adapt under a held stressor

The record, section 0 item 3: near-perfect adaptation is found, "as a model fitted to clinical data, [for] cortisol
under sustained drive of the stress axis (gland mass as the integrator, weeks)"; the 2.2 table row is headed "Stress
axis, cortisol" and gives as what returned: cortisol "returns to baseline levels but ACTH remains blunted".

The full text (`pubmed_connector_fulltext_PMC7364861.json`) says the opposite about cortisol while the stressor is
held: "The mass growth causes a return to baseline of hypothalamic CRH and ACTH, due to negative feedback by
cortisol", and "The enlarged functional masses result in elevated cortisol levels during the stress period, but in
adapted (that is, baseline) levels of CRH, ACTH". The model's equations (6) to (10) give the same: the two mass
equations pin x1 (CRH) and x2 (ACTH) at 1, and cortisol x3 settles wherever g1(x3) u = 1, that is, raised with the
input. The sentence the record quotes is from the stages "after HPA over-activation stops": "which occurs 2-6 weeks
after resolution of HPA over-activation, cortisol returns to baseline levels but ACTH remains blunted". That is a
recovery after the input is removed, which the record's own note 6 of 2.2 says is not adaptation ("Every row above
is of the second kind" does not hold for this row).

What the source does support, and it is useful: an integral loop (gland mass) in which the adapting quantities are
CRH and ACTH and the downstream hormone stays moved for as long as the input is held. That is a third pattern beside
the raphe and the locus coeruleus, and it strengthens the record's conclusion 4 (adaptation belongs to a loop and to
a named quantity in it, not to a node kind). Correction owed: section 0 item 3, the 2.2 row (title, "what
returned", "what stayed moved": cortisol and the masses), and any reading that the settled state shows cortisol at
rest. Grade unchanged: a model, one source.

### B2. "The moved quantity is receptor coupling" is not what the cited sources say, and one of them says the contrary

The record states as measured that under sustained reuptake inhibition the raphe's adapting quantity is the 5-HT1A
autoreceptor's **coupling**, number unchanged (2.2 row; 2.5 "autoreceptor coupling (5-HT1A)"; 2.6 C5 "the raphe's
adapting quantity is receptor coupling"; option A2 "the 5-HT1A autoreceptor's coupling"; the `couples_primary`
mapping). The two sources cited are Czachura and Rasmussen 2000 and Le Poul et al. 1995.

- Czachura and Rasmussen (abstract) report a shifted dose-response to 8-OH-DPAT, "indicating a desensitization of
  the 5-HT1A receptor". No site of the desensitisation is named.
- Le Poul et al. (abstract) read their unchanged agonist and antagonist binding as "suggesting that neither the
  density nor the coupling of these receptors to G-proteins were probably altered". The record quotes the binding
  result and draws "coupling" from it; the authors draw the reverse.

So what is measured in the sources read is a reduced functional response of the neuron to the agonist, with
binding unchanged; where the change sits is not in them. A second source found in this check supports the record's
word and disagrees with Le Poul's reading: Castro, Diaz, del Olmo and Pazos 2003 (Neuropharmacology 44:93, PMID
12559126, abstract only): density unchanged, 8-OH-DPAT-stimulated GTP-gamma-S binding in the dorsal raphe "+3.7 vs.
+31.2% in vehicle", and "fluoxetine-induced desensitization of 5-HT(1A) autoreceptors occurs at G protein level".
Under the source rules a disagreement between sources is recorded beside the row, not settled silently. Correction
owed: state the measured thing (functional desensitisation, binding unchanged), record Le Poul's own inference and
Castro's contrary measurement side by side, and mark the mapping to `couples_primary` as resting on a source the
pass did not read (abstract read here; full text owed). The mechanical round's point stands too: "a desensitization
of the 5-HT1A receptor" is Czachura's wording, placed in a cell that cites Le Poul.

Two smaller things in the same row, for the same correction. (a) Le Poul's desensitisation is in "approximately 40%"
of neurons at day 3 and "60-80%" at day 21: the population's firing is back at baseline while a fifth to two fifths
of recorded neurons show no desensitisation, so "the loop adapts with unit gain through this receptor" is more than
the two abstracts carry; the record's "not settled" for exactness covers it, but option B1's unit gain should say
so. (b) 2.6 says the adapted plateau "is not x/(1 + kappa) with a modest kappa but, within measurement, zero", while
2.2 note 4 says no source read gives the adapted level with an interval. The second statement is the true one.

### B3. The GABA cap's mechanism is stated, and no source read names it; two abstracts name a different one

The record: the cap on brain GABA under transaminase inhibition is "the decarboxylase's product-inhibition edge
(metabolite `inhibits`)" (2.2 row), and 2.3 opens the counter-case with "Measured ... a pool whose synthesis its own
level inhibits does reach a settled state".

- What is measured in the sources read: GABA about twofold at 3 to 4 g a day and no higher at 6 g (Petroff 1996;
  Mattson 1994). The reduced synthesis is the authors' hedged inference: "These observations suggest that GABA
  synthesis may decrease at high GABA levels"; "appear to reduce GABA synthesis". None of the abstracts names the
  decarboxylase or product inhibition. So "Measured" in 2.3 covers an inference, and the edge type is the pass's
  own. Petroff 1996 also reports "a gradual decrease in brain GABA in two patients over 1 to 2 years", which is not
  a settled level.
- A second route, found here (abstracts only): Rimvall, Sheikh and Martin 1993 (J Neurochem 60:714, PMID 8419546),
  rat, seven days of the transaminase inhibitor: GABA 2.3-fold, GAD67 **protein** down 75 to 80 per cent, GAD65
  unchanged, GAD67 mRNA unchanged; "This effect may be mediated by a decreased translation of the GAD67 mRNA and/or a
  change in the stability of the GAD67 protein". Rimvall and Martin 1994 (PMID 8133268): "both GABA and GAD67
  protein levels reached new steady-state levels after two to four daily injections". Sheikh and Martin 1998 (PMID
  9669322): regional.

Consequence for the record's proposals: the sourced cap is a slow change in an enzyme's **amount**, set by the
pool's level and not through transcription. That is neither a metabolite `inhibits` edge nor
`regulates_transcription_of`, and it has a clock of days (it belongs in 2.5's "comparable" rows, not among the fast
pools). The rule that a step takes only what a source names for it applies: the row should say "mechanism not named
in the sources read; rat sources name GAD67 protein", and 2.3's last sentence ("the cap is a product-inhibition
edge to be curated") should become "the cap is whatever a source names", with this case as the example of a cap
that is not an edge the present relation list holds. The good news for 2.3 is that the settled state under a lost
consumer is then measured (rat), not only inferred from a dose plateau.

### B4. "Every pool is an integrator, by type" (conclusion 4, section 2.3, option A1) generalises a special case, and the recommendation does not carry the condition

K2 is correct for what it models: one inflow that does not depend on the pool's level, one saturable consumer. The
record then says of 9.167 (2)'s typed candidates that they "are integrators in this sense, all of them, by mass
balance", and that "the sources favour (A1) now".

Mass balance gives only that total outflow equals total inflow at a settled state. The rest needs conditions the
record states for K2 and drops afterwards:

1. **Supply independent of the pool's level.** A pool made by a reversible step, by a product-sensitive enzyme or by
   transport toward an equilibrium has a restoring force of its own: as it rises its supply falls. Then the flux
   does not adapt exactly and the level has a ceiling set by the supply side. The record's own counter-case (GABA)
   is one of these, and B3 above shows the form it takes. Nothing read says this is the exception among brain
   pools.
2. **One consumer.** With a second sink in the graph, the flux through the perturbed consumer is rerouted, not
   restored; what adapts is the sum.
3. **All sinks in the graph**, which row 9.167 (2) already asks and a Fable pass is owed for.

The evidence for the by-type statement is one derivation and one abstract (fibroblasts fed a labelled lipid whose
only fate is an irreversible lysosomal step: the best case for condition 1), against one counter-case. That
supports "a pool whose supply does not see its level and whose consumer is single is an integrator of its flux",
which is a property to be shown per pool or per class of supply, not a node kind. Under the modelling rule, "no
ceiling and no bend on the in-flux edges, by type" applied where the supply does see the level would be the less
physiological version unless those supply-side dependencies are edges the graph holds; the record does not say
whether they are. Correction owed: A1 and question 1 carry the conditions, and "the only one the sources support
for a whole node kind" is narrowed to what K2 and Leinekugel show. The first-order statement (the pool moves by 1/e
times the consumer's loss) stands as derived under the same conditions.

Related, smaller: 2.6 B7 calls the absence of a settled state below the threshold "measured physiology". Measured
in Leinekugel's abstract is the turnover of fed substrate against residual activity; the accumulation without a
settled state is the model's (the abstract speaks of "substrate accumulation rates"). It is a sound inference and
should be marked as one.

---

## 2. Non-blocking findings

**N1. Sharma, Klee and Nirenberg 1975 is cited for a clock and for near-perfect adaptation; the abstract carries
neither.** "activating and deactivating neural circuits hours after the initial event" is the abstract's closing
speculation about memory. Its words for the time course are "delayed in onset and relatively stable". So 2.5's
"hours" and item 6's "the cyclase compensation (hours)" are not measured in what was read, and the classification
"fast" is not settled. The abstract says the increase "counteracts the inhibitory influence of morphine", not that
activity returns to control; the table says so ("not settled"), but section 0 item 3 lists the cyclase under "Where
near-perfect adaptation is measured". The full text (PMC432926) is owed for both.

**N2. `PROTEIN:ADRA2A` is named where the source says only "alpha2-adrenoceptor".** Szabo and Blier's abstract
names no subtype and clonidine does not select one. The record withheld a gene in the opioid row on exactly this
ground. The mapping is marked "would need" and curates nothing, so nothing is built on it, but the row should either
name a source for the subtype on locus coeruleus neurons or say "subtype not named in the source read". Also, item 4
calls the 5-HT1A and alpha-2 autoreceptors "two receptors of one family"; they are not one receptor family, and the
table's own wording ("the same node kinds and relations") is the accurate one.

**N3. The locus coeruleus row is sound for what it says; "the alpha-2 autoreceptor does not adapt" should be worded
per loop.** Szabo and Blier support no recovery of firing (68 per cent down at 2 days at the same dose, 66 at 7, 80
at 21) and an unchanged clonidine effect on those neurons. Bearing the other way for the receptor in general: their
second paper of 2001 (PMID 11750178, in the pass's saves, listed "read and not used") reports the high-dose
clonidine effect attenuated in hippocampus, read as heteroreceptor desensitisation; and O'Connor et al. 2005 (JPET
313:510, PMID 15644432, abstract found here) report reduced alpha-2-stimulated GTP-gamma-S binding under chronic
transporter blockade (regions not in the abstract). This fits the record's own conclusion (a loop, not a kind) and
means A2's exclusion should read "the somatodendritic response on locus coeruleus neurons under this treatment",
not the receptor. One source, abstract only, as the record says.

**N4. "Would be over-active on stopping" (2.6, C5) is an unmarked inference, and a measured case exists.** El
Mansari, Okamoto and Blier 2026 (J Psychopharmacol 40:1997, PMID 42678081, open access; abstract found here): after
14 days of a serotonin reuptake inhibitor and 2 days without it, "a marked increase in the suppressed firing rate of
NE neurons and a doubling of the normalized firing rate of 5-HT neurons". It supports the inference, gives the
"lowered" reading a measured case, and adds a second locus coeruleus observation (suppressed under the serotonin
compound as well). To read in full and cite; until then the sentence should be marked inferred.

**N5. Ubiquinone: "brain mostly oxidised, unlike heart, liver and kidney", "agreed by three sources", overstates.**
Aberg et al. (abstract) say brain and lung are exceptions to "70-100%" reduction, which is "less than 70 per cent",
not "mostly oxidised"; the value was not read. Dominiak's ratios are taken "under fully oxidizing conditions", and
by that method heart is mostly oxidised too (tissue 0.25, mitochondria 0.24), so that source does not set brain
apart from heart in the way claimed. Vitvitsky et al. is a comparison (heart more reduced than brain). What three
sources agree on is the ordering; the share is not sourced. Section 0 item 9 says "two sources", 3.3 says three,
and item 9 lists the share under "Sourced here". The record's standing ("method-dependent and not settled") is
right; the summary lines should match it.

**N6. Glutathione's total: the repository holds a slower number that the record leaves out.** The timescale record's
row gives "about 13 h in rat brain [N13]" and "mouse brain half-life 59.5 to 79.1 h [N23]" (its "13 to 60 h" line).
The record carries only 13 h and classes the cofactor totals "fast". With a half-life of two and a half to three
days, the total's own rise takes one to two weeks, which is comparable to, not fast against, a short-half-life
compound's rise. Conclusion 7 (not conserved against weeks or a lifetime) survives; "fast" for glutathione, and
"turn over in hours" as a summary of the three totals, do not. NAD's brain value is unread, as the record says, so
of the three "sourced" totals only biopterin is an hours-scale brain figure (and that from neuronal cultures).

**N7. Not-settled item 7 has an answer for biopterin in abstracts the pass did not try.** GTP cyclohydrolase I is
feedback-inhibited by BH4 through its regulatory protein: "GFRP mediates feedback inhibition of GTP cyclohydrolase I
activity by ... BH4" (Yoneyama and Hatakeyama 2001, PMID 11274478; Maita et al. 2004, PMID 15448133; abstracts,
enzyme level). K1's three cases assume a source that does not see the pool. With synthesis falling as BH4 rises,
BH4 is partly pinned by a second mechanism and the settled answer is none of K1's three. This does not undo 3.4's
logic (the settled state is fixed by where source and loss act, not by shares); it adds a term, and option M1's
check should read "a source, a loss, and any regulation of the source by a form, each on a sourced form". Whether
the regulatory protein is expressed in the monoamine cell classes is not read and matters for the row.

**N8. The sizing of the redistribution loop's gain for biopterin (0.987 to 0.998) is an illustration, not a sourced
range.** Algebra: for two forms the loop gain is k/(k + eps), where k is the interconversion rate constant out of
the form that bears the loss; so the ratio depends on which form loses, which the record lists as not settled. The
numbers used divide a half-life (quinonoid BH2's autoxidation, 0.9 to 5 min) by a turnover time (6.4 to 6.7 h), two
different measures (a factor of 1.44), and the autoxidation is a side route out of the recycling loop, not the
recycling step. The qualitative statement (any real loss puts the gain below one, so the strict test does not
refuse the loop) is correct and is all that 3.4 needs.

**N9. Option C1's hard end of range is an idealisation of the source, and should be recorded as one if chosen.** In
Ma et al. the integrating node loses its zero-order kinetics as it nears either end, over a scale set by the
Michaelis constants ("(1-B) ≫ K_CB and B ≫ K_F_B_B'" is the condition for integration); the restoring force returns
smoothly there. The source's shape is the identity in the interior with a bend near the ends, not a clip. C1 is the
limit of small constants. It is far closer to the source than 37f's bend from rest, and the record's ranking of C1
over C3 stands; but a hard clip in place of a sourced approach to the bound is a simplification that the modelling
rule asks to be stated with the decision.

**N10. K1's reach.** Checked by hand: conserved (+0.667, -0.167); loss from A (0, -0.5); loss from B (+1.0, 0);
equal rate constants, the conserved answer. The general statement (weights are shares of the loss flux) is exact
for first-order losses and a source that does not see the pool. The record should say that linear interconversion,
first-order loss and a fixed source are assumed, since N7 shows a case where the third fails.

**N11. Small points.** (a) Liu et al.: "consumed largely by PARPs and sirtuins" is "In cell lines"; 3.4 uses it
without the qualifier (the conclusion that the loss acts on the oxidised form does not depend on it). (b) Section
0 item 3's heading "in the brain systems the graph holds" sits over rows whose table cells say "no node today".
(c) Mattson et al. 1994 is in a journal supplement; whether supplement papers were refereed is not stated where it
was read, so under the undetermined-review rule it is not cited alone. It is not: Petroff 1996 stands beside it.
The blanket line in section 7 ("All are journal articles in peer-reviewed journals") should except it. (d) The
committed `derivation_checks_output.txt` prints a pool of x8.1e16 for e = 0.9 at a 90 per cent loss where the
record says, correctly, no steady state (the mechanical round's point). (e) Karin's abstract save
(`d2630e08e15333e1.txt`) is not in section 7.

---

## 3. Conclusions that survived the attempt to refute them

- **"Integrator" and "saturation" each mean two things (section 1).** Ma et al.'s full text, Ni et al. and Qian and
  Del Vecchio support the reading as cited, in context. The inference that an integrator's in-edges cannot inherit
  9.167 (1)'s edge map is sound.
- **Raphe firing returns to baseline under held reuptake inhibition; locus coeruleus firing does not** (Czachura
  and Rasmussen; Szabo and Blier). Both in anaesthetised rats by single-unit recording, so the comparison is by one
  method. C5 "confirmed with a measured case of each sign" stands, in rodents, with exactness not settled.
- **No node kind is an integrator by kind (conclusion 4, first half).** It stands, and B1's corrected reading of
  Karin adds a case inside one loop (ACTH adapts, cortisol does not).
- **Visual cortex and hippocampal cultures** (Hengen; Slomowitz): support what they are cited for, including the
  point that the adapted quantity is a population rate.
- **K1 to K4** are correct as algebra. K3 and K4 carry no physiology and are presented that way.
- **The sourced totals are not conserved against weeks or a lifetime (conclusion 7), and A13 belongs to the acute
  layer (conclusion 8).** The logic holds for any total with a real loss; the strength of the evidence is narrower
  than the summary says (N6) and the settled answer needs the regulation term where one exists (N7).
- **Resting shares are mostly not settled (conclusion 9).** The record's own grading is accurate, apart from the
  ubiquinone summary (N5). The ascorbate share is plasma, and the record says so.
- **Measured, inferred and open are kept apart** in most places. The exceptions are the ones listed: 2.3's
  "Measured" (B3), "coupling" (B2), "would be over-active" (N4), "measured physiology" (B4), "within measurement,
  zero" (B2), Sharma's clock (N1).

---

## 4. Against CLAUDE.md's rules

- **Closest to physiology unless justified.** Options D2 and D3 are correctly flagged as numerical choices needing a
  recorded justification. Two more need the same flag: C1's hard clip (N9) and A1 applied by type where a pool's
  supply sees its level (B4). B2 (a sourced residual where one is measured) is correctly named as the closest to
  physiology.
- **One method across populations compared.** Followed where it matters (raphe against locus coeruleus). The
  shares table marks methods on rows; the ubiquinone summary compares tissues across three methods as if they
  agreed on a share (N5). 2.5 sets clocks from cultures, anaesthetised rats and human spectroscopy side by side; for
  a coarse fast-or-slow sort this is tolerable, and the table should say the methods differ.
- **No gene by analogy.** The record applies it well in its argument (the alpha-2 loop is not given an integrator
  because the 5-HT1A loop has one) and in the opioid row. It slips at `PROTEIN:ADRA2A` (N2) and at the named
  mechanism for the GABA cap (B3), where a step is given a form no source read names.
- **A measurement carries its graph.** Followed: nothing is measured, the 12 November 2026 counts are marked
  history and Opus-unconfirmed, and the Human-GEM version read (v2.1.1, against the worktree's v2.0.1 pin) is
  stated.
- **Sources.** Abstract-only readings are marked. Single-source rows say so. A failed source was followed by a
  second route in most cases; the publishers' pages were named as not tried. Not tried and cheap, as this check
  showed with five searches: a second source for the site of 5-HT1A desensitisation, for the GABA mechanism, for
  the regulation of biopterin synthesis, and for the state after stopping. Licences and `docs/references.bib`
  entries are left to Opus, as the record says. The pass folder is in scratch space; the Dominiak sentences are a
  hand copy, which the mechanical round has since matched against Europe PMC's full text.
- **Wording.** The record keeps the wording rule of 5 December 2026.

---

## 5. What the owner's questions should look like after the corrections

Question 1 (which nodes are integrators): A1 should be offered with its conditions (supply that does not see the
pool, one consumer, every sink in the graph), not as holding for the node kind (B4). A2's first candidate should be
described as "the 5-HT1A autoreceptor's functional response on raphe neurons; the site is disputed between two
sources" (B2), and the stress axis should be offered, if at all, as a loop in which ACTH adapts and cortisol does
not (B1). Question 4 (a pool past capacity) stands, with the no-settled-state behaviour marked as inferred from a
measured turnover threshold. Question 5 (M1) gains the regulation term (N7). Questions 2, 3, 6 and 7 are unaffected
except that C1 carries N9's note.

## 6. Reads owed (in order of what rests on them)

1. Castro et al. 2003 in full (not in Europe PMC; publisher's page through the reader, or the owner's copy), and
   Le Poul et al. 1995 in full, for B2.
2. Rimvall, Sheikh and Martin 1993; Rimvall and Martin 1994, for B3.
3. Sharma, Klee and Nirenberg 1975, PMC432926, for N1.
4. El Mansari, Okamoto and Blier 2026 (open access), for N4.
5. A source naming the alpha-2 subtype on locus coeruleus neurons, for N2; O'Connor et al. 2005 (PMC4353408) for N3.
6. The regulatory protein's expression by cell class, for N7.
7. The full texts the record already lists as owed (Hengen, Slomowitz, Blier and de Montigny) for exactness.
