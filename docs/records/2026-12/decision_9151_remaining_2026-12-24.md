# Decision 9.151: the 35 remaining adjudication items, ruled 24 December 2026

Row 9.151's status cell listed four things as open after the rulings of 8 December 2026: the Golgi pair
(sheet Nos. 72 to 77), the GitHub pages, the group 2 and 3 removals (sheet Nos. 37 to 57) and the GPX
record's questions (sheet Nos. 80 to 82 and 177). Its body named five more that the accepted answers of
8 December raised and did not answer. The owner agreed at 04:06Z on 24 December 2026 that these should be
put to him the way sheet Nos. 5 to 36 were put, one recommendation per item in one batch ("I also agree
for 9.61 and 9.151"), and at 04:23Z, on that batch, he ruled: **"Accept all"**.

So this record carries the grounds and the measurements, and the row carries the ruling, under the rule of
21 December 2026 that a ruling which would take its row past the 19,000-character ceiling is recorded in
the row with its working in a record the row names. Row 9.151 stood at 18,867 characters before this.

**What was ruled: 35 items, not 37.** Sheet No. 79, which asked the owner to confirm a session's reading
of his "option b" and "hold out" of 8 December, was already closed by the row as it landed: the row and
`configs/decision_status.json` both record "the nine proposed rows (GPX1, GPX2 or GPX4; MAR01389 held
out; the other six curated on Fable)". The unread GitHub pages are a reading job and stay open.

**Whose reading the grounds are.** This session's, on the sheet
(`docs/records/2026-12/owner_question_sheet_2026-12-08.md`), the item 21 transmitter and calcium record,
the Golgi pair record, the GPX rows record and the two answer files of 8 December, read at main
`4333c329`. Nothing was re-derived from the 8 December passes' sources. Figures marked **measured** were
read off release v0.5 in this working tree on 24 December 2026; the rest are those records' own.

**The model this was done on, flagged as the rule asks.** The recommendations were written by an Opus
session from the records already filed, with no source found or read for them, where the comparable batch
of sheet Nos. 5 to 36 was answered by a Fable pass. Under "Research done on another model ... is flagged
where it is recorded and rechecked by a Fable pass before it is relied on", three Fable passes rechecked
every item of this record against the filed records on 24 December 2026, in three parts: Nos. 37 to 47,
Nos. 48 to 57, and the Golgi pair with the GPX questions and the five leftovers. **They overturned no
ruling**: each pass reports that every recommendation is an option its record puts and that none runs
against the records. They found fifteen faults in the grounds as first written, one of them a sentence
that read as though MAR02559's rule were GPX2 alone, and each is corrected above. What they could not
check is named at the end of this record.

## Three measurements that bear on the whole batch

1. **Release v0.5 is already built on Human-GEM 2.1.1**, so the removals have already taken effect. Of
   the 137 group 2 and 3 removals, **136 are absent from v0.5's `graph` and `graph_full` node sets; the
   one present is MAR03138**, which is the one the item 21 record says the owner had already ruled and
   which carries five rows in `configs/human_gem_corrections.csv`. 94 of the 102 twin reactions are
   present. **Measured.** So accepting a removal ratifies the graph that exists, and restoring one would
   have cost a corrections row and a rebuild.
2. **None of the 137 holds an ion of the electrical layer** and none touches a transmitter node, that
   being group 1's definition. **Measured** from the pass's own `reaches_graph_155.tsv`.
3. **Groups 2 and 3 were not holding the rebuild**; `configs/decision_status.json` said so. What they
   held is step (3)'s count (9.173) and its disclosure, since the owner ruled on 8 December that each
   removed reaction is counted only once adjudicated. **That count can now be taken.**

## The rule applied across the batch

Every removal is accepted as option (i), and **none of the six gene-rule sub-options is taken**. Each of
them narrows or widens a gene rule on a ground the records do not carry: generic or class activity (48's
R91, 50's R112), substrate class with no source read naming the substrates (39), a substrate question the
pass states it did not read (51's R115), the removed row's own gene rule (51's R124), or UniProt alone
with upstream's own paper against it (56's R150). The owner ruled "no choosing genes by analogy" on
8 December 2026 and confirmed that it holds generally and not for No. 61 alone. The drafted
rows stay on file in
`docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/proposed_rows_2026-12-08.csv`
and none is in `configs/human_gem_corrections.csv` (**measured**).

## 1. The group 2 and 3 removals, sheet Nos. 37 to 57 (135 reactions, R20 to R154)

Each is ruled option (i), accept the removal. What each is, and what accepting it costs where it costs
something:

- **No. 37, MAR04696 to MAR04698, cytosolic choline to betaine, no twin.** The one item of the 21 whose
  record states a "closest to physiology" reading rather than nothing, and that reading is accept: "A
  cytosolic ALDH7A1 step is real enzymology but has no substrate supply in the model." Three sources agree
  that the human enzyme is mitochondrial and does not use NAD+, two of them naming ubiquinone, and UniProt's
  mitochondrial line is by similarity with Barrett and Dawson's work in rat liver. **Against it, and the
  record says so:** "For MAR04697 the sources do not agree with upstream's reason taken alone", a cytosolic
  NAD+ betaine aldehyde dehydrogenase existing in ALDH7A1; what the cytosolic step lacks once MAR04696 goes
  is a cytosolic source of betaine aldehyde. Choline is the acetylcholine precursor, which is why the item
  was flagged; the step that leaves is the cytosolic one.
- **No. 38, MAR08543, MAR08544, MAR10423, MAR10424, MAR12221, MAR12230.** Exact duplicates, or exchange
  reactions, which are model boundaries and not biochemical steps.
- **No. 39, MAR12262 and MAR12294, the ATP-driven export of hyocholate and taurohyocholate.** Accepted
  with upstream's joined rule `ABCC2 or ABCB11 or ABCC3` on the twins, not option (ii) or (iii). **No
  source read** names hyocholate or taurohyocholate for any of the three transporters, and the four papers
  the reactions cite were not read, so neither option rests on a measurement on these substrates: option
  (ii) withholds ABCC2 on an argument from substrate class, which is its own text's ground, and option (i)
  takes upstream's form, which is the one that adds ABCC2 to the twin. **The cost of option (i), and it is
  the live one:** UniProt gives ABCC2 sulfated bile salts only, neither substrate here is sulfated, and it
  gives ABCB11 and ABCC3 unsulfated taurine conjugates, ABCC3's by similarity to the rat protein. So the
  rule asserts an export by ABCC2 that no source supports, and a perturbation of any of the three moves
  this step. **Measured:** MAR10103 and MAR10101 each carry catalysis from all three in v0.5.
- **No. 40, the eight cytosolic vitamin D catabolism copies.** CYP24A1 is mitochondrial by UniProt, the
  mitochondrial copy of each step survives, and six of the eight have no gene support.
- **No. 41, the six intermembrane-space CYP2E1 copies.** CYP2E1 is "an ER enzyme fed by NADPH, not an
  intermembrane-space enzyme fed by FMNH2". Five ER copies survive and the cytosolic MAR08034 carries
  4-nitrophenol; MAR20032's ER copy, MAR20031, is itself removed, as R154 under No. 57.
- **No. 42, twelve sterol side routes, R54 to R56 included. Cost, as a disclosure and not a finding:**
  the enzymes of the real route, MSMO1, NSDHL and HSD17B7, sit on the ER membrane by UniProt while
  upstream keeps the pathway in the cytosol and leaves the ER copy incomplete (MAR02302 has no gene and
  bypassed HSD17B7 and MSMO1). That is a compartment simplification inherited from upstream; rebuilding
  the ER copy step by step would be new curation beyond a removal's adjudication. **Honest part:** R52 and
  R53 go because the removals above left them unconnected and not because a source says the step does not
  occur, CYP11A1's mitochondrial 20-hydroxylation being real biochemistry the model keeps only in the
  cytosol.
- **No. 43, MAR01806 and MAR03209, CYP27A1 written as an NAD+ dehydrogenase.** A P450 oxidises with O2
  and adrenodoxin, and the step survives as MAR01610 and MAR01608, so these lose a form and not a step.
  Option (iii) was withdrawn on 8 December.
- **No. 44, the five beta-GalNAc-globoside reactions.** The gene on the removed synthesis is contradicted
  by UniProt. **Honest part:** that no human enzyme makes the compound rests on upstream and on PMID
  14724282, which nobody read.
- **No. 45, MAR08512, MAR08514, MAR08610, MAR04840, MAR08111, MAR08365.** Two sources agree on R64 and
  R66; acetone is not an MCT1 substrate and the diffusion MAR02222 carries R69's step. **Honest part:**
  R65, R67 and R68 rest on upstream, with UniProt only indirectly or not at all.
- **No. 46, MAR01518, MAR08922, MAR01857, MAR01861, MAR02290, MAR02298, MAR01597, MAR10395.** A
  peroxisome does not border the extracellular space, which settles the four bile-salt rows. MAR01518 and
  MAR08922, the metanephrine exports, have no gene, and on the pin both sit in the neuronal graph as
  uncatalysed ATP-driven exports of an adrenaline metabolite, which is a reading of the deletion rule's
  code and not a look at a built graph; four of the eight rest on upstream alone, with no stated reason at
  all for MAR01518.
- **No. 47, MAR03161, MAR08703, MAR08706.** GSTK1's conjugating activity is significant only with the
  model substrate. Dopaminochrome is a dopamine oxidation product, so this is the nearest of the 50 to a
  transmitter and still outside the transmitter list. MAR08703 and MAR08706 rest on upstream and the
  chemistry, UniProt's CYP26 entries not having been read that round.
- **No. 48, fifteen bile-acid and sterol removals with a twin; R91's option (iii) not taken. Cost,
  measured:** MAR03815's twin MAR01611 carries **no catalysis edge at all** in v0.5, so a real cytosolic
  step stays uncatalysed and no gene perturbation reaches it. That is the treatment the owner gave
  MAR11311 at No. 6, where a gene-less reaction stays and is checked inert. Option (iii) would have put
  ALDH3A1 or ALDH9A1 there on the generic aldehyde-dehydrogenase activity alone. MAR03210 shares that
  gene-less twin, and R86's surviving twin MAR01608 gains ADH1B on upstream alone, no source having been
  read for ADH1B on this sterol.
- **No. 49, fourteen merged duplicates of pull request 1090. Honest part:** MAR07056's CYP3A genes were
  never checked against a second source and rest on upstream, MAR01338 loses its hydration direction on
  two papers nobody read, and pull request 1177 changes R100's twin again, as it does R151's and R153's at
  No. 57.
- **No. 50, MAR00087, MAR03928, MAR06815, MAR06817; R112's option (iii) not taken**, its own text making
  it conditional on a source the owner accepts, and none was read. **Cost, the largest gene loss in the
  batch:** MAR06815 carried twenty genes and its surviving twin MAR12023 carries GSTM2 alone
  (**measured**), so nineteen glutathione transferases lose this step on upstream's say-so. If those
  genes are ever wanted back, the form is widening the twin's rule to the cytosolic mu-class transferases
  once a source is read, which is what option (iii) offers and nothing supports yet, not option (ii),
  which would restore a duplicate differing from the twin in its genes only: the double statement of one
  step that the BGT1 answer of 8 December called a physiological error. **Worth knowing:** this is
  dopamine's oxidation chemistry, one step from a transmitter; pull request 1177 changes R111's twin
  again; and the record leaves to the owner whether beta-alanine, a glycine- and GABA-receptor agonist,
  belongs on the transmitter list at all.
- **No. 51, twelve glycolipid duplicates; neither R115's nor R124's option (iii) taken.** R115's would
  add LCT to MAR12035, which carries GLB1 alone (**measured**), on a substrate question the pass states
  it did not read. R124's reads the other way from how it sounds: MAR00826 **already carries NEU1 beside
  NEU2, NEU3 and NEU4** (**measured**), so (iii) would have constrained NEU1 to a CTSA-and-GLB1 complex,
  and its ground is the removed reaction's own gene rule, UniProt naming "the multienzyme complex" and no
  partner. **The cost of leaving it out:** UniProt's NEU1 entry says the enzyme is "strictly dependent on
  its presence in the multienzyme complex", so the accepted form keeps NEU1 as a stand-alone catalyst
  against the one source read. The dependence has a source; the membership does not.
- **No. 52, MAR02283 and MAR02300**, keeping the 2 ATP form; option (iii), 1 ATP for uniformity with
  MAR01870, is not taken, no source read deciding it. **Cost:** upstream is not uniform here, pull request
  1105 having moved plasma-membrane bile-salt export to 1 ATP, so the model carries two ATP costs for
  related exports. Neither form has a measured ratio or a gene.
- **No. 53, the eight cytosolic vitamin E omega-oxidation copies.** Direct UniProt support for the
  surviving gene, CYP4F2 on the ER twins; the cleanest eight in the batch.
- **No. 54, seven glycan and phenylpropionate duplicates.** R139 and R140 are contradicted by UniProt;
  R141 and R142 rest on upstream alone.
- **No. 55, the five lipid peroxidation shortcuts.** Non-enzymatic radical reactions lumped into one
  line; neither form is a mechanism and the twin's is the one that balances. No second source was sought
  for the lumped stoichiometry.
- **No. 56, MAR00449, MAR01169, MAR08611; R150's option (iii) not taken.** This was the one sub-option
  this session would have taken if any were taken: keeping PRODH2 on the surviving MAR03838 by the
  drafted row, on UniProt's own words that the enzyme "can also use proline ... but with a very much
  lower efficiency". It is left out because the row would rest on UniProt alone and the drafted row's own
  second source is against it: upstream's pull request 1081 gives "a turnover on proline too low to carry
  physiological flux", citing the paper UniProt's line cites, which nobody read. **Measured:** MAR03838
  carries PRODH alone. The removal is right either way: MAR08611 is the mitochondrial FAD-pool proline
  step, the same step survives in a better form, and PRODH2 is lost from it with UniProt's support.
- **No. 57, MAR09553, MAR04132, MAR04414, MAR20031.** FAM227B is lost with UniProt's support. **Cost, as
  a disclosure:** R154 removes the copy in the compartment the enzyme is actually in, CYP2E1 sitting on
  the ER membrane by UniProt, and the copy upstream kept is the one the model can connect; that is the
  same simplification disclosed at No. 42. **Worth knowing:** pull request 1177, in no release, changes
  the twins of R151 and R153 again, so these two are read again under No. 12's rule if 1177's form is
  ever taken.

## 2. The Golgi pair, sheet Nos. 72 to 77

- **No. 72: option (iii), the pair is left out.** Three sources that resolve the organelle agree the
  Golgi is not one calcium compartment, and a single node with all four routes matches the medial row
  only: it would let IP3 empty a compartment that IP3 in fact fills, and a SERCA blocker empty one that a
  SERCA blocker fills faster. The one filling edge with direct neuronal support is SPCA1 at the trans
  side, which the sources say IP3 does not empty, so option (i) would have joined a filling step and an
  emptying step the sources put in different sub-compartments. Option (ii) is not neutral: it carries
  gene-to-reaction claims nothing read supports in any cell, SERCA uptake into the Golgi for ATP2A1 and
  ATP2A3 and Golgi release for RYR1 and RYR3, and for RYR2 in neurons, where the one study that looked did
  not see it.
  **What the ruling costs, measured, and it is not nothing:** release v0.5 already holds both reactions,
  MAR20213 with catalysis from ATP2A1, ATP2A2 and ATP2A3 and MAR20216 from ITPR1, ITPR2, ITPR3, RYR1,
  RYR2 and RYR3. So **the pair leaving the import is a build owed before the rebuild**: two reaction
  nodes and eighteen edges go. The ruling also closes sheet No. 25's conditional, the SPCA step's product
  staying the Golgi-lumen currency sink.
- **No. 73, Q1: an undifferentiated SH-SY5Y neuroblastoma line does not count as the "neuronal source"
  of (iii).** The record calls it a tumour line of neural-crest origin and not a neuron, the work is one
  laboratory's, and those cells do not express significant ryanodine receptors, so even there the source
  covers MAR20213 whole and only the IP3 half of MAR20216. What the answer keeps intact is the sink test:
  on neuronal evidence a Golgi pool has a sourced filling edge and no sourced emptying edge. **An
  attribution to correct while this is recorded:** "a sink with one edge" is a comment in
  `mechanistic_pathway_learning/graph/reactome_import.py`, not words of decision 9.75, which does not
  mention the Golgi; an earlier Fable check established that and the Golgi record still carries the
  misattribution.
- **No. 74, Q2: does not arise under (iii).** Recorded, not ruled. Option (a), upstream's lists as they
  come, is the only one that is not the record's own inference, ATP2A2 for MAR20213 being marked in the
  record as that.
- **No. 75, Q3: does not arise**, being asked only under option (i).
- **No. 76: a single pool would assert for the whole organelle what holds for one part of it.** The same
  ground as (iii); the record's own answer to "can one Golgi node carry what the sources state?" is "not
  faithfully".
- **No. 77, Q4: the unread material is not wanted before the ruling, and the Europe PMC retry for Pinton
  1998 stops.** Zatti 2006 is the only one of the three that could turn the "no" into a "yes", and the
  same laboratory's next paper says of those experiments "we used primarily HeLa cells", so the record
  calls it unlikely; Pinton 1998 and Van Baelen 2004 bear on the HeLa numbers. From the record, that
  route has answered HTTP 500 seven times for PMC1170857, with a time-out logged by the second fix pass and
  another by the second recheck. **Disclosed
  limitation:** the ruling stands with Zatti 2006 named and unread against it, and reopens if anyone
  reads it.

## 3. The GPX record's questions, sheet Nos. 80 to 82 and 177

**Measured:** MAR02559 and MAR02545 are both in release v0.5 as reactions with no catalysis edge, so none
of the proposed gene rules is applied yet and every answer here is cheap.

- **No. 81, MAR02545 at all: option (b), narrowly.** Its gene-rule row is held and its equation and name
  rows stand. The only traces for this substrate cannot be squared with the paper's own bar chart, the
  blank-coloured trace falling fastest, no product was identified, and there is no second measurement for
  any of the three enzymes on either substrate. A gene edge that may be wrong is worse here than no gene
  edge, because it makes a GPX1, GPX2 or GPX4 perturbation propagate through a step they may not
  catalyse. **Cost:** the reaction is one-way with no enzyme, which no gene perturbation reaches; its
  direction rests on Powell 1995 and the pinned model's own arachidonate twin. **A step that is the
  owner's, not a session's:** a question to the paper's corresponding author about Fig. S3G would settle
  it, and nobody is recommending he spend it.
- **No. 80, GPX2 in the two rules: option (c), GPX2 on MAR02559 only.** Under No. 81's answer this comes
  to keeping the ruling of 8 December for MAR02559 alone. On MAR02545 nothing but a general sentence
  speaks for GPX2, and UniProt's curators, reading the same paper, left GPX2 off both reactions; on
  MAR02559 the paper "at least says the product was seen with each isoform", so there the gene has a
  statement of its own, though with no GPX2 chromatogram shown. **The honest part, and it cuts against
  this answer:** on MAR02559 too GPX2's reading is not supported by a measurement above the blank, which
  is the same defect the row is held for on MAR02545. **This narrows the ruling of 8 December**, which is why it was put to the owner rather than
  treated as bookkeeping. Upstream's develop branch gives MAR02559 the nine-gene rule of MAR00960, GPX2
  among the nine.
- **No. 82, the route to the figures: the `www.ebi.ac.uk` supplementary-files call is the provider's own
  programmatic service, so the route is open and the cells stand.** It is the same provider as
  `europepmc.org`, EMBL-EBI; it is a documented REST service; that host's robots file allows it; the
  path-level refusal on `europepmc.org` was recorded and respected; and `CLAUDE.md` prefers a provider's
  programmatic service. **What the other answer would have cost:** findings 1 and 2 falling back to the
  text-only evidence, "very low" twice, the Fig. 4 legend's definition of the transparent bars and
  UniProt's omission, with the named cells reworded before the rows are used. No. 80 would stand on that
  evidence, since all three statements are about GPX2; No. 81 would lose its first ground, the Fig. S3G
  traces having no text-only counterpart, and would rest on the missing product and the missing second
  measurement alone. Moot, the route being ruled open.
- **No. 177, MAR02560 and MAR02571: they are read again, as one short pass and not before the rebuild.**
  They carry a nine-gene rule by analogy to the 15(S) substrate, six of those genes have no measurement
  on any EPA hydroperoxide in anything read, and GPX2's measurement on the 15(S) analogue is the
  under-twice-the-blank one. The owner's general rule against choosing genes by analogy was made on
  8 December, after those rows were written. The record is explicit that a ruling here is not precedent
  for them.

## 4. The five items the accepted answers of 8 December left open

The row's body named these five and the status cell did not; the status reconciliation pass of
24 December found the same.

- **Sheet No. 17, whether the doubled statement found for BGT1 is asked for GAT1 to GAT3: yes, as its own
  item, on the v5 graph and before the draw.** Reactome's export holds "GAT1-3 mediate Na+/Cl- dependent
  GABA transport" and Human-GEM v2.1.1 holds MAR09613 and MAR04691, which looks like the same double
  statement the BGT1 answer called a physiological error rather than a stylistic one; and GAT1 to GAT3 is
  the main GABA reuptake route. From the record and unchecked here: GAT1's mRNA is several hundred times
  BGT1's in mouse brain, and the answer's own caveat is that this is mouse and that the human bulk ratio
  on the held base graph is about 3 to 1, so how much larger GAT1's share is in the human brain is not
  shown. The answer itself recommended nothing on it. **Cost:** a
  reading pass that can only be done on a built graph, and if it is confirmed it changes GABA uptake
  edges, which is why it belongs before the draw.
- **Sheet No. 20, whether ATP12A's sodium mode is wanted: no, now or later.** The mode has one source for
  it (ion fluxes in HEK 293 cells) and one against it (the same human complex in insect-cell membranes,
  where sodium inhibits the ATPase); the 3 Na+ : 2 K+ ratio is the Na+/K+ ATPase's class equation and neither
  paper measures a ratio for ATP12A; and the protein is an apical epithelial pump, 0.23 TPM in brain and
  not flagged brain-expressed on the held base graph. So the mode has one source and the ratio is
  borrowed, and the row would carry the borrowed ratio. **Cost:** if ATP12A does run a sodium mode in a brain cell the model misses
  it; the route stays available as one row on MAR05429 if a rebuild ever flags ATP12A brain-expressed.
  **Passed on, not a ruling:** the same answer noticed that ATP4A is flagged brain-expressed while its
  obligate partner ATP4B is not, so if the build admits a reaction when any one gene of its rule is
  flagged, MAR08892, a gastric proton pump, would move potassium in the neuronal graph. A session's check
  on the v5 graph.
- **Sheet No. 26, the two stores of Chen-Engerer 2019 against the single 9.75 pool: recorded, with one
  short read before the draw and no split of the pool as the default.** It is one laboratory in one cell
  type, CA1 pyramidal neurons; a commentary on it asks whether both stores are in the ER at all; and Sharp
  1993's "may interact to varying degrees" cuts against reading the separation as general. **On the other
  side, and the answer puts it there:** Abdul-Ghani 1996, a third laboratory, reports a distinct
  ryanodine pool in dentate granule neurons 23 years earlier, which reads as such a report where
  Chen-Engerer writes that none exists for central neurons; the answer says the two are not reconciled
  there, Chen-Engerer's reference 8 not having been read. **Why the timing matters:** splitting the 9.75 pool would
  change the graph the draw is made on, so it is looked at before the draw or not at all.
- **Sheet No. 30, upstream's 39 other PXMP2 transports: all 39 are ruled at once, adopted as v2.1.1 gives
  them, with MAR03848's note that PXMP2 is one route of at least two, and read with sheet No. 71's ruling
  on whether a peroxisomal pore counts as a pore under 9.112.** It is one gene and one change across all 40, and only MAR03848 touches a
  transmitter node, which is the only reason it was on the sheet. **Not checked by anyone:** no record
  lists the other 39 reactions or their substrates, and the pore passes solutes of up to 200 to 300 Da, so
  whether every one of the 39 falls under that has been read by nobody. **The honest part:** this departs from the rule that related decisions are decided
  one by one, which is why it was put to the owner as its own item; and the evidence under all 40 traces
  to one laboratory, with the one independent experimental paper found pointing to another role for the
  family.
- **Sheet No. 32, KYAT3 on MAR08607: no, not now.** The support is Cooper 2022, from the same laboratory
  as Cooper 2004, and UniProt's KYAT3 entry marks glutamine as inferred from another entry rather than
  measured on the human protein, with glyoxylate as the acceptor, and does not list this keto acid.
  **Cost:** if KYAT3 does catalyse the step, a KYAT3 perturbation misses the methionine salvage route; no
  transmitter edge is involved either way, the glutamate edge being gone under the accepted answer
  regardless. It becomes a drafted row the day a second source is read.

## What this leaves owed

1. **The Golgi pair leaves the import at the rebuild** (sheet No. 72, option (iii)): a build, not a
   ruling.
2. **MAR02545's gene-rule row is held, and GPX2 is kept on MAR02559 alone of the two**, its rule staying
   GPX1 or GPX2 or GPX4 (sheet Nos. 80 and 81): the nine proposed rows are curated accordingly before they
   are used.
3. **Step (3)'s count (9.173) can now be taken and disclosed**, every removed reaction having been
   adjudicated.
4. **Three readings, each scheduled and none of them the owner's to do:** GAT1 to GAT3's double statement
   and the Chen-Engerer two-store question, both before the draw, and MAR02560 and MAR02571 beside the
   GPX rows after the rebuild.
5. **Still open on the row:** the unread GitHub pages.

## What the Fable rechecks could not check

Each pass read only the filed records, so every quotation in this record is checked against those records
and not against the papers behind them. None of the three could check the **measured** figures: the
release is parquet and their containers had no parquet reader and installed nothing, so the v0.5
measurements in this record rest on this session's own reading of `data/releases/v0.5` with the
repository's stdlib parquet reader. Two further claims were left unverified: that one evidence base
covers all 40 PXMP2 transports, which no record states, and whether sheet No. 71 has been ruled, which
the PXMP2 item is read with.

Nothing in this record was built, and no corrections row was written for it.
