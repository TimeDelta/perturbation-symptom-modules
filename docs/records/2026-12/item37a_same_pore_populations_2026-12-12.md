# Item 37a, `[P 1]`: the same-pore table and the population list over the 56 pore reactions (12 December 2026)

A research pass (P1-SAMEPORE, queue item 13) of 12 December 2026, on claude-fable-5-2 throughout. It proposes and
rules nothing. Nothing in the repository was edited but this record, its progress log
(`item37a_same_pore_populations_2026-12-12.progress.md`), its table
(`item37a_same_pore_populations_2026-12-12.csv`, 118 rows) and the script that wrote the table
(`item37a_same_pore_populations_2026-12-12_build_table.py`). Pages read are saved, each with its address, time and
SHA-256, in the pass folder
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/P1-SAMEPORE_pages/`
(text extracted from them under its `work/`). According to PubMed, the records, PMCIDs and DOIs of the papers are as
cited here.

**Corrected on 12 December 2026 after its two checks** (`item37a_same_pore_populations_2026-12-12.check.md`, B1 and
B2, and `.mech.md`, findings 1 to 4), by a fix pass on claude-fable-5-2 whose log is
`item37a_same_pore_populations_2026-12-12.fix.progress.md`. The table (CSV) and its script were not changed. What
changed: the strict grain's tie-breaks are written out and its count is given as a range (sections 2 and 3); the
named pores that cross the table's populations are listed (section 4); option A says which part of each option is the
physiological one (section 9); and four small corrections (Cui 2001's DOI, a quotation of 37a (v), the "Homotetramer"
sentence, the G protein gene count).

**Corrected again on 12 December 2026 after its second checks** (`.recheck.md` and `.mech2.md`), by a second fix pass on
claude-fable-5-2 whose log is `item37a_same_pore_populations_2026-12-12.fix2.progress.md`. The table (CSV) and its
script were not changed. What changed: Storch et al. 2012's statement that TRPC1 forms channels with TRPC3, -6 and -7
is added to the crossings of section 4 and to the range, whose lower end moves from 85 to 84 (sections 1, 3, 8 and
9); the sentence of section 4 on what the count carries now says eight unruled rows; and section 11 gives Seharaseyon
et al. 2000's own address at jbc.org.

**What the list was measured on.** No v5 graph exists (`data/processed` is empty on this machine). The 56 pore
reactions and their 260 catalyst genes are those of `item37a_pore_reactions_2026-12-06.md`: a scratch build of 6
December 2026 from commit `4fc91c9c`, Human-GEM 2.0.1 and the Reactome release-98 exports of 4 December 2026, not a
committed graph and not the rebuild. Every statement here about which catalysts a reaction holds is a statement about
that build. The v0.4 release was not read.

## 1. The answer in brief

1. **The table exists now.** For each of the 56 reactions the CSV says which catalysts are pore-forming subunits,
   which of those are named by a source as assembling into one pore, which catalysts are auxiliary or not channel
   subunits at all, and the quotation behind each. 197 of the 260 catalyst genes are pore-forming subunits placed in
   a population; 63 are auxiliary subunits, scaffolds, kinases, a receptor and G protein subunits, or members whose
   removal is already ruled.
2. **Neither 47 nor 52 is the count, and the count depends on one choice no ruling has made.** Counting one
   population per reaction family and applying only the splits already ruled (37a (v) and the rulings of 17 November)
   gives **56 populations** (13 of them on more than one reaction; 74 pore nodes). Splitting every reaction in the
   direction rulings 1 and 2 of 17 November split K_ATP and the anoctamins (subunits not named in one pore are
   separate populations) gives **98** as the table is built (14 on more than one reaction; 117 pore nodes), because
   the nine Nav alpha subunits, the ten Cav alpha-1 subunits, the Kv subfamilies, the four bestrophins, the four ClC
   channels and others do not co-assemble. **98 is not a count by one rule.** It rests on tie-breaks of the pass's
   own (section 2), and on the same sources the finer grain runs from 84 or 89 (every channel-forming statement read
   joins, with or without the ruled splits) through 98 to more than 98 (ruling 1's standard, co-assembly shown in
   neurons, asked of every family). Section 3 gives each number with its rule, and where 47 and 52 may have come
   from.
3. **Five things found on the way bear on rulings** (section 5): TCDB's entry text says the Tweety proteins may not be
   pores at all, against UniProt; TCDB's entry for ANO6 does not support a chloride-selective pore; ENaC is written
   twice (`RCT_2672334` and `MAR_ENAC_SODIUM`); several K2P pores that sources name span two reactions (TWIK1 with
   TREK1 in astrocytes); and 18 strict-grain populations have no pore gene at 1 TPM in any GTEx brain tissue.
4. **The residue** (section 6): full texts read for Cui 2001, Hofmann 2002, Storch 2012 and Bröker-Lai 2017 (Tien
   2013 was read on 28 November). Seharaseyon 2000, Pountney 2001 and Köhler 1993 could not be read in full by a
   permitted route. The ranking behind Kir6.1's reason has no quotation in any source read, but has a measurement in
   the pinned human single-nucleus table (section 7). TCDB's entries for ANO6, the bestrophins and the Tweety family
   were read.

## 2. What a population is here, and how each row is sourced

37a's own words: "The classes a reaction can contain are those whose defining subunits can assemble from its
catalysts"; "One weight per pore population, with a curated, sourced table of which reactions are the same pore,
reaching the single-ion pores too, since overlapping catalysts are not proof of one pore"; and, in its part (v), "the
non-selective TRP reaction `RCT_3295579` is split into one node per co-assembled population". The rule against
analogy (CLAUDE.md, 8 December 2026) is applied to membership: a subunit is put in a population only where a source
read names it in that pore with another member, or as that pore on its own.

The table therefore carries two population columns, because the rulings so far use two grains:

- **`population_at_reaction_grain`**: one population per reaction family, split only where a ruling split it
  (alpha-7; TRPC1/4 and TRPC1/5 and the other TRP populations; Kir6.1 and Kir6.2; ANO1, ANO2, ANO6; Nax). This is the
  grain at which the rulings draft speaks of "Nav, Cav1, Cav2, Cav3, BK, SK, anoctamin, ASIC, AMPA" (section 12 of
  `docs/item37_rulings_draft_2026-11-13.md`).
- **`population_id`** (the strict grain): subunits are joined where a source read names them in one channel. It goes
  in the direction of ruling 2 of 17 November (ANO1, ANO2 and ANO6 "three populations by the same rule") and of
  ruling 1 (K_ATP two), and it separates subunits that never share a pore. It is not those rulings' standard applied
  to every reaction, and it is not one rule: the column as built rests on the five tie-breaks listed at the end of
  this section.

Sources, in the order 37a (vi) and the curation rule ask: UniProtKB reviewed human entries (subunit and function
comments; 117 of the catalysts from the 27 November copy and 143 read on 12 December 2026, with KCNJ14 read again, so
all 260 catalysts), TCDB's entry
text (the SLC26 entries read 28 November; 1.A.17.1, 1.A.46 and 1.A.48 read 12 December), the Concise Guide to
PHARMACOLOGY 2023/24: Ion channels (Alexander et al. 2023, PMC11339754, the 27 November copy), and primary papers
where a ruling turned on them. A row whose assembly rests on one source says so in its `second_source` cell. Every
quotation in the CSV was checked by the build script to be a substring of its saved source; for quotations carried
from the passes of 27 and 28 November the check is against the quotation cells of that check's
`values.checked.csv`, which it had verified against the saved copies.

The strict grain has a stated limit: it is only as fine as the sources read. Seven genes stand alone in the table
because UniProt names no partner for them: KCNA3 and KCNA10 ("Homotetramer"); KCNC4 ("Homotetramer (Probable).
Heterotetramer of potassium channel proteins (By similarity)", which names none); KCNH3, KCNH4 and KCNH8 ("homo- or
heterotetrameric complex of pore-forming alpha subunits", which names none); and KCNJ14, whose subunit field is empty
in both saved copies. A primary paper not read may join any of them to its subfamily. The Guide's sentence for Kv
("Heteromeric channels can only be formed within subfamilies (e.g. Kv1.1 with Kv1.2; Kv7.2 with Kv7.3)") permits
heteromers within a subfamily and does not name each. A subfamily grain for those seven genes (Kv1, Kv2, Kv3, Kv4,
Kv7, Kv10, Kv11, Kv12 as eight populations and Kir2 as one) would give 92; it joins genes that no source read names
with a partner, so it is membership by family resemblance and not a sourced count (the check's point 2.4).

**The tie-breaks inside the strict column** (written out on 12 December 2026 after check B1; each is the pass's own
choice unless a ruling is named, and none is stated by a source):

1. **What evidence joins.** Inside a family, any statement of a shared channel joins, whatever its preparation or
   evidence level: recombinant, "By similarity", "May" and "Probable" included. So KCNQ4 is in Kv7 on "May form a
   functional heteromultimeric channel with KCNQ3", KCNH6 and KCNH7 are with KCNH2 on "Heteromultimer with KCNH6/ERG2
   and KCNH7/ERG3 (By similarity)", KCNK9 is with KCNK3 on "Heterodimer with KCNK3 (By similarity)", and HCN3 is in
   HCN on "Interacts with HCN1 (By similarity)" beside its entry's general "homo- or heterotetrameric complex of
   pore-forming subunits". No native evidence is asked.
2. **The ruled splits are held to a stricter standard than tie-break 1.** Ruling 1 splits K_ATP "unless sources show
   the two co-assemble in neurons". Cui et al. 2001 (HEK293) names the co-assembly: "Kir 6.1 and Kir 6.2 readily
   coassemble to produce functional channels"; Tien et al. 2013 (recombinant): "TMEM16A coimmunoprecipitated with the
   more closely related homolog, TMEM16B". Under tie-break 1 both pairs would be joined. They are apart in the column
   because the rulings stand, so K_ATP and ANO1/ANO2 are counted by a stricter rule than every other family. Two more
   ruled splits are apart by ruling and not for want of a source: alpha-7 (UniProt, CHRNA7: "Can also form
   heteropentamers with CHRNB2, mainly found in basal forebrain cholinergic neurons") and TRPC1/4 against TRPC1/5
   (UniProt, TRPC4: "Heterotetramer with TRPC1 and/or TRPC5"; Bröker-Lai et al. 2017, section 6). A third is apart by
   37a (v) against one source read: TRPC1/4 and TRPC1/5 against TRPC3/6/7 (Storch et al. 2012, recombinant: "TRPC1
   was shown to form functional heteromeric, receptor-operated channel complexes with TRPC3, -4, -5, -6, and -7";
   Hofmann et al. 2002 and Bröker-Lai et al. 2017 do not have it, section 6).
3. **A named co-assembly that crosses the column's families does not join; the CSV records it as a partner or note.**
   The boundary is the family the pass kept (Reactome's reaction for the K2P channels; the Guide's subfamily for Kv;
   the single subunit for TRPV1 and TRPV3), not a reaction as such: three of the unruled crossings lie inside one
   reaction. Section 4 lists them all. This is where the column is finer than a pore that sources name.
4. **A bare "Interacts with" across families does not join** (KCNV1 "Interacts with KCNC4 and KCND1"; P2RX4
   "Interacts with P2RX7 (via C-terminus)"), although inside a family it was taken with the entry's other sentences
   (HCN3, tie-break 1).
5. **A chain is one population.** A strict unit is a connected set of subunits, not one pore. Kv7 holds KCNQ1 only
   through KCNQ5 ("Heterotetramer with KCNQ1"); the glycine receptor joins its three alpha subunits only through GLRB;
   P2X1-6 is a chain; in ENaC "the delta (SCNN1D) subunit replaces the alpha (SCNN1A) subunit", so that statement
   makes the two alternatives and not partners; Kv2 is a star on KCNB1. In these rows the unit is coarser than a
   pore.

## 3. The count: 56 at the reaction grain, 84 to 98 and above at the finer one, against 47 and 52

**Counted by the build script from the table as built:**

| Grain | Populations | On more than one reaction | Pore nodes (reaction by population) |
|---|---|---|---|
| Reaction grain with the ruled splits | 56 | 13 | 74 |
| Strict column as built (tie-breaks 1 to 5 of section 2) | 98 | 14 | 117 |

**The range, each number with its rule** (added 12 December 2026 after check B1; arithmetic on the table, with the
crossings of section 4; the node figures were not recounted for the rows that are not in the table):

| Rule, applied to every family | Populations | What it takes |
|---|---|---|
| Reaction grain, the anoctamin and K_ATP splits undone | 53 | rulings 1 and 2 reopened (option A (c)) |
| Reaction grain with the ruled splits | 56 | nothing; a mixed method (below) |
| Every channel-forming statement read joins, across families and reactions, the ruled splits too; a chain is one population | 84 | rulings 1 and 2, the alpha-7 split, the TRPC1/4, TRPC1/5 split and the split of both from TRPC3/6/7 reopened |
| The same, the ruled splits kept | 89 | nothing reopened; the ruled families then stand on a stricter standard than the rest |
| Strict column as built, with the seven partnerless Kv and Kir2 genes put in their subfamilies | 92 | membership by resemblance (section 2); not a sourced count |
| Strict column as built | 98 | tie-breaks 1 to 5 |
| Ruling 1's standard everywhere: joined only where a source read shows the co-assembly in native tissue | more than 98; not counted | the preparation behind each UniProt statement, which the subunit comments mostly do not give; "By similarity" and "May" statements would not join |

From 98: the four crossing K2P families as one (95); TRPV1 with TRPV3 (94); Kv2, Kv3, Kv10 and Kv11 as one (91);
Kir4.1/5.1 with Kir2 (90); GABA_A-rho with GABA_A (89); then the ruled pairs, K_ATP (88), ANO1 with ANO2 (87), alpha-7
with the heteromeric nicotinic set (86), TRPC1/4 with TRPC1/5 (85), TRPC3/6/7 with them through TRPC1 (84; Storch et
al. 2012, the one source read that has it). Counting bare "Interacts with" statements too would take Kv3.4 and Kv4
into the Kv set and P2X7 into P2X (81). The joined sets are connected sets, larger than any
pore a source names (the Kv set would hold 20 genes, against the Guide's "can only be formed within subfamilies"). The
crossings come from a search of the saved UniProt subunit comments of all 197 pore genes for the symbol of a gene in
another population, and from Cui 2001, Tien 2013 and Storch 2012; a crossing stated only under an alias, or only in
a paper not read, is not in it.

CHRNA9 (with CHRNA10 in hair cells; excluded as not brain-expressed) is still a catalyst of `RCT_629595` on the 6
December build and is counted in neither. The carrier node of `MAR06534` (SLC26A2, SLC26A8) is not a pore population.
The seven anoctamins and six Kir2/4/5 genes whose removal is ruled and not built are counted as removed.

That the reaction-grain count equals the number of reactions is a coincidence of two movements: 13 populations sit
on more than one reaction, which lowers the count, and the splits raise it by as much (the TRP reaction alone holds
12 populations).

**Inferred, and not verifiable.** Neither earlier table is held anywhere (the 6 December record and the 28 November
check both say so). Two observations, offered as such:

- The 17 November table had "52 populations" before the owner accepted its questions 1 to 3. Those three rulings
  each add populations at the reaction grain: K_ATP from one to two (+1), the anoctamins from one to three (+2), Nax
  out of `MAR_SODIUM_LEAK` (+1). 52 + 4 = 56, this record's reaction-grain count. The same assumption gives 12
  populations on more than one reaction and 68 pore nodes, against that table's "11" and "65", so the match is on the
  headline number and not on all three. It is consistent with the 17 November table having been at the reaction
  grain; it does not show it.
- 47 is the count the conductance pass of 16 November used, a day before that table. Nothing read says how it was
  reached, and no arrangement of this record's populations was found that gives 47 without choices of its own.

**What follows for No. 48 of the 7 December sheet.** Option (a) there ("`[P 1]` gives the count, and 37a (vii) gets a
dated note") is what the evidence supports: 47 and 52 are both history, and the count is 56 at the reaction grain
and between 84 and 98, or above, at the finer one, according to the rule (the table above). Which grain and which
rule is a decision this record cannot take, because it changes relative weights at `VM_c`: with one counted unit per
population, the Kv reaction carries one unit at the reaction grain and thirteen in the strict column, the Nav
reaction one or nine. The options are in section 9.

One point for that decision, on this pass's reading of the uniform-method rule (CLAUDE.md states the rule for a
quantity measured across populations; applying it to the grain at which populations are defined is the pass's
reading, not the rule's words). The anoctamins and K_ATP are at present split by ruling 1's standard, which asks for
co-assembly shown in neurons, and every other family is counted at the reaction grain. A count that mixes the two
puts three units on the anoctamin reaction for subunits that do not co-assemble and one unit on the Nav reaction for
nine that do not either. The strict column as built does not remove the mix: it joins every other family on
recombinant and "By similarity" statements and keeps those two apart on the rulings' stricter standard (tie-break 2).
One method across families is reached only by choosing one row of the range table and applying it to the ruled
families as well.

## 4. The table, reaction by reaction

One line per reaction; the CSV holds one row per reaction and population with the partners, the quotations, the
sources, the second source, the brain-expression column and the notes. Bold names are the CSV's `population_id`.

| # | Reaction | Name (class) | Populations at the strict grain, with their pore genes in this reaction | Population(s) at the reaction grain | Catalysts in no population |
|---|---|---|---|---|---|
| 1 | `MAR06058` | transport of chloride (cytosol to extracellular) (single ion (Cl-)) | **SLC26A7** (SLC26A7); **SLC26A9** (SLC26A9) | SLC26 chloride pore | - |
| 2 | `MAR06534` | transport of chloride (cytosol to extracellular) (single ion (Cl-)) | **SLC26A7** (SLC26A7); **SLC26A9** (SLC26A9) | SLC26 chloride pore | SLC26A2, SLC26A8 |
| 3 | `MAR05433` | transport of K+ (cytosol to extracellular) (single ion (K+)) | **KATP_Kir6.1** (KCNJ8); **KATP_Kir6.2** (KCNJ11) | K_ATP Kir6.1; K_ATP Kir6.2 | ABCC8, ABCC9 |
| 4 | `RCT_9648983` | HTR3A pentamer:5HT transports Na+,K+,Ca2+ (5-HT3) | **5HT3** (HTR3A) | 5-HT3 | - |
| 5 | `RCT_975311` | HTR3 pentamers:5HT transport Na+,K+,Ca2+ (5-HT3) | **5HT3** (HTR3A, HTR3B, HTR3C, HTR3D, HTR3E) | 5-HT3 | - |
| 6 | `RCT_399711` | Activation of Ca impermeable AMPA receptors (AMPA) | **AMPA** (GRIA1, GRIA2, GRIA3, GRIA4) | AMPA | - |
| 7 | `RCT_399712` | Activation of Ca permeable AMPA receptors (AMPA) | **AMPA** (GRIA1, GRIA3, GRIA4) | AMPA | - |
| 8 | `RCT_420980` | Activation of Ca permeable AMPA receptors (AMPA) | **AMPA** (GRIA1, GRIA3, GRIA4) | AMPA | - |
| 9 | `RCT_438037` | Membrane depolarization upon activation of Ca impermeable AMPA receptors (AMPA) | **AMPA** (GRIA1, GRIA2, GRIA3, GRIA4) | AMPA | - |
| 10 | `RCT_1296043` | Activation of HCN channels (HCN) | **HCN** (HCN1, HCN2, HCN3, HCN4) | HCN | - |
| 11 | `RCT_2730664` | UNC79:UNC80:NALCN transports Na+ extracellular region to cytosol (NALCN) | **NALCN** (NALCN) | NALCN | UNC79, UNC80 |
| 12 | `RCT_432164` | Ca2+ influx into the post-synaptic cell (NMDA) | **NMDA** (GRIN1, GRIN2A, GRIN2B, GRIN2C, GRIN2D) | NMDA | ACTN2, CAMK2A, CAMK2B, CAMK2D, CAMK2G, DLG1, DLG2, DLG3, DLG4, LRRC7, NEFL |
| 13 | `RCT_3295580` | TRPM4,5 transport extracellular Na+ to cytosol (TRPM4/5) | **TRPM4** (TRPM4); **TRPM5** (TRPM5) | TRPM4/5 | - |
| 14 | `RCT_451310` | Activation of Edited Kainate receptors (kainate) | **kainate** (GRIK1, GRIK2) | kainate | - |
| 15 | `RCT_451311` | Activation of Ca-permeable Kainate receptors (kainate) | **kainate** (GRIK1, GRIK2, GRIK3, GRIK4, GRIK5) | kainate | CALM1, DLG1, DLG3, DLG4, NCALD |
| 16 | `RCT_622325` | Activation of highly sodium permeable postsynaptic nicotinic acetylcholine receptors (nicotinic, neuronal) | **nAChR_het** (CHRNA3, CHRNA4, CHRNB2, CHRNB4) | nicotinic, heteromeric neuronal | - |
| 17 | `RCT_622326` | Activation of highly calcium permeable nicotinic acetylcholine receptors (nicotinic, neuronal) | **nAChR_het** (CHRNA2, CHRNA3, CHRNA4, CHRNA5, CHRNA6, CHRNB2, CHRNB3, CHRNB4) | nicotinic, heteromeric neuronal | - |
| 18 | `RCT_629595` | Activation of highly calcium permeable postsynaptic nicotinic acetylcholine receptors (nicotinic, neuronal) | **nAChR_het** (CHRNA2, CHRNA3, CHRNA4, CHRNA5, CHRNA6, CHRNB2, CHRNB3, CHRNB4); **nAChR_a7** (CHRNA7); **nAChR_a9** (CHRNA9) | nicotinic, heteromeric neuronal; nicotinic alpha-7; (excluded by ruling B: not brain-expressed) | - |
| 19 | `RCT_210420` | Ca2+ influx through voltage gated Ca2+ channels (single ion (Ca2+)) | **Cav2.1** (CACNA1A); **Cav2.2** (CACNA1B); **Cav2.3** (CACNA1E) | Cav2 | CACNA2D2, CACNA2D3, CACNB1, CACNB2, CACNB3, CACNB4, CACNG2, CACNG4 |
| 20 | `RCT_3295579` | TRPs transport extracellular Ca2+ to cytosol (single ion (Ca2+)) | **TRPA1** (TRPA1); **TRPV1** (TRPV1); **TRPC1/4** (TRPC1, TRPC4); **TRPC1/5** (TRPC1, TRPC5); **TRPC3/6/7** (TRPC3, TRPC6, TRPC7); **TRPM1/3** (TRPM1, TRPM3); **TRPM2** (TRPM2); **TRPM6/7** (TRPM6, TRPM7); **TRPM8** (TRPM8); **TRPV2** (TRPV2); **TRPV3** (TRPV3); **TRPV4** (TRPV4) | TRPA1; TRPV1; TRPC1/4; TRPC1/5; TRPC3/6/7; TRPM1/3; TRPM2; TRPM6/7; TRPM8; TRPV2; TRPV3; TRPV4 | - |
| 21 | `RCT_9701055` | TRPA1 tetramer transports Ca2+ from extracellular region to cytosol (single ion (Ca2+)) | **TRPA1** (TRPA1) | TRPA1 | - |
| 22 | `RCT_9701141` | TRPV1 transports Ca2+ from extracellular region to cytosol (single ion (Ca2+)) | **TRPV1** (TRPV1) | TRPV1 | - |
| 23 | `RCT_2684901` | ANOs transport cytosolic Cl- to extracellular region (single ion (Cl-)) | **ANO1** (ANO1); **ANO2** (ANO2); **ANO6** (ANO6) | ANO1; ANO2; ANO6 | ANO10, ANO3, ANO4, ANO5, ANO7, ANO8, ANO9 |
| 24 | `RCT_2744228` | CLCN1/2/KA/KB transport cytosolic Cl- to extracellular region (single ion (Cl-)) | **ClC-1** (CLCN1); **ClC-2** (CLCN2); **ClC-Ka** (CLCNKA); **ClC-Kb** (CLCNKB) | ClC plasma-membrane channels | BSND |
| 25 | `RCT_2744242` | TTYH2/3 transport cytosolic Cl- to extracellular region (single ion (Cl-)) | **TTYH2** (TTYH2); **TTYH3** (TTYH3) | TTYH2/3 | - |
| 26 | `RCT_2744349` | TTYH1 transports cytosolic Cl- to extracellular region (single ion (Cl-)) | **TTYH1** (TTYH1) | TTYH1 | - |
| 27 | `RCT_2744361` | BESTs transport cytosolic Cl- to extracellular region (single ion (Cl-)) | **BEST1** (BEST1); **BEST2** (BEST2); **BEST3** (BEST3); **BEST4** (BEST4) | bestrophins | - |
| 28 | `RCT_9659568` | ANO1 transports cytosolic Cl- to extracellular region (single ion (Cl-)) | **ANO1** (ANO1) | ANO1 | - |
| 29 | `RCT_975340` | GABR heteropentamers:GABA transport Cl- from extracellular region to cytosol (single ion (Cl-)) | **GABA_A** (GABRA1, GABRA2, GABRA3, GABRA4, GABRA5, GABRA6, GABRB1, GABRB2, GABRB3, GABRD, GABRG2, GABRG3, GABRQ) | GABA_A | ARHGEF9 |
| 30 | `RCT_975389` | GLRA:GLRB:Gly transports extracellular Cl- to cytosol (single ion (Cl-)) | **GlyR** (GLRA1, GLRA2, GLRA3, GLRB) | glycine receptor | - |
| 31 | `RCT_975449` | GABRR pentamers:GABA transports extracellular Cl- to cytosol (single ion (Cl-)) | **GABA_A-rho** (GABRR1, GABRR2, GABRR3) | GABA_A-rho | - |
| 32 | `RCT_1013020` | Activation of GIRK/Kir3 Channels (single ion (K+)) | **GIRK** (KCNJ3, KCNJ5, KCNJ6, KCNJ9) | GIRK | GABBR1, GABBR2, GNB1, GNB2, GNB3, GNB4, GNB5, GNG10, GNG11, GNG12, GNG13, GNG2, GNG3, GNG4, GNG5, GNG7, GNG8, GNGT1, GNGT2, KCNJ10, KCNJ12, KCNJ15, KCNJ16, KCNJ2, KCNJ4 |
| 33 | `RCT_1296024` | Activation of ATP sensitive Potassium channels in neuroendocrine cells (single ion (K+)) | **KATP_Kir6.1** (KCNJ8); **KATP_Kir6.2** (KCNJ11) | K_ATP Kir6.1; K_ATP Kir6.2 | ABCC8 |
| 34 | `RCT_1296035` | Activation of Ca2+ activated Potassium channels with  Intermediate conductance (single ion (K+)) | **IK** (KCNN4) | IK (KCa3.1) | - |
| 35 | `RCT_1296037` | Activation of Ca2+ activated Potassium channels with large conductance (single ion (K+)) | **BK** (KCNMA1) | BK | KCNMB1, KCNMB2, KCNMB3, KCNMB4 |
| 36 | `RCT_1296039` | Activation of Ca2+ activated Potassium channels with small conductance (single ion (K+)) | **SK** (KCNN1, KCNN2, KCNN3) | SK | - |
| 37 | `RCT_1296045` | Activation of Potassium transport channels (single ion (K+)) | **Kir1.1** (KCNJ1); **Kir4.1/5.1** (KCNJ10, KCNJ16) | Kir1.1/Kir4.1/Kir5.1 ("potassium transport channels") | - |
| 38 | `RCT_1296046` | KCNJs transport K+ from the extracellular region to cytosol (single ion (K+)) | **Kir2** (KCNJ2, KCNJ12, KCNJ4); **Kir2.4** (KCNJ14) | Kir2 | - |
| 39 | `RCT_1296127` | Activation of voltage gated Potassium channels (single ion (K+)) | **Kv1** (KCNA1, KCNA2, KCNA4, KCNA5, KCNA6, KCNA7); **Kv1.3** (KCNA3); **Kv1.8** (KCNA10); **Kv2** (KCNB1, KCNB2, KCNF1, KCNG1, KCNG2, KCNG3, KCNG4, KCNS1, KCNS2, KCNS3, KCNV1, KCNV2); **Kv3** (KCNC1, KCNC2, KCNC3); **Kv3.4** (KCNC4); **Kv4** (KCND1, KCND2, KCND3); **Kv7** (KCNQ1, KCNQ2, KCNQ3, KCNQ4, KCNQ5); **Kv10** (KCNH1, KCNH5); **Kv11** (KCNH2, KCNH6, KCNH7); **Kv12.1** (KCNH8); **Kv12.2** (KCNH3); **Kv12.3** (KCNH4) | Kv | KCNAB1, KCNAB2, KCNAB3 |
| 40 | `RCT_1296348` | Activation of TWIK-related K+ channel (TREK) (single ion (K+)) | **TREK** (KCNK2, KCNK4, KCNK10) | TREK/TRAAK | - |
| 41 | `RCT_1299297` | Activation of THIK (single ion (K+)) | **THIK1** (KCNK13) | THIK | - |
| 42 | `RCT_1299304` | Activation of tandem pore domain in a weak inwardly rectifying  K+ channels (single ion (K+)) | **TWIK1** (KCNK1); **TWIK2** (KCNK6); **KCNK7** (KCNK7) | TWIK | - |
| 43 | `RCT_1299318` | Activation of TASK (single ion (K+)) | **TASK** (KCNK3, KCNK9) | TASK | - |
| 44 | `RCT_1299338` | Activation of TRESK (single ion (K+)) | **TRESK** (KCNK18) | TRESK | - |
| 45 | `RCT_1299359` | Activation of TALK (single ion (K+)) | **TALK** (KCNK16, KCNK17) | TALK | - |
| 46 | `RCT_1369017` | Activation of ATP sensitive Potassium channels in muscle cells (single ion (K+)) | **KATP_Kir6.1** (KCNJ8); **KATP_Kir6.2** (KCNJ11) | K_ATP Kir6.1; K_ATP Kir6.2 | ABCC9 |
| 47 | `RCT_2671885` | ASIC trimers:H+ transport extracellular Na+ to cytosol (single ion (Na+)) | **ASIC1-3** (ASIC1, ASIC2, ASIC3); **ASIC5** (ASIC5) | ASIC | - |
| 48 | `RCT_2672334` | SCNN channels transport extracellular Na+ to cytosol (single ion (Na+)) | **ENaC** (SCNN1A, SCNN1B, SCNN1D, SCNN1G) | ENaC | - |
| 49 | `MAR_HCN_CURRENT` | mixed sodium and potassium current through HCN channels (HCN) | **HCN** (HCN1, HCN2, HCN3, HCN4) | HCN | - |
| 50 | `MAR_SODIUM_LEAK` | sodium leak into the cytosol (NALCN) | **NALCN** (NALCN); **Nax** (SCN7A) | NALCN; Nax | - |
| 51 | `MAR_NAV_SODIUM` | sodium entry through voltage-gated sodium channels (Nav) | **Nav1.1** (SCN1A); **Nav1.2** (SCN2A); **Nav1.3** (SCN3A); **Nav1.4** (SCN4A); **Nav1.5** (SCN5A); **Nav1.6** (SCN8A); **Nav1.7** (SCN9A); **Nav1.8** (SCN10A); **Nav1.9** (SCN11A) | Nav | - |
| 52 | `MAR_P2X_CATION_ENTRY` | cation entry through ATP-gated P2X receptors (P2X) | **P2X1-6** (P2RX1, P2RX2, P2RX3, P2RX4, P2RX5, P2RX6); **P2X7** (P2RX7) | P2X | - |
| 53 | `MAR_CAV1_CALCIUM` | calcium entry through L-type voltage-gated calcium channels (CaV1) (single ion (Ca2+)) | **Cav1.2** (CACNA1C); **Cav1.3** (CACNA1D); **Cav1.4** (CACNA1F); **Cav1.1** (CACNA1S) | Cav1 | - |
| 54 | `MAR_CAV3_CALCIUM` | calcium entry through T-type voltage-gated calcium channels (CaV3) (single ion (Ca2+)) | **Cav3.1** (CACNA1G); **Cav3.2** (CACNA1H); **Cav3.3** (CACNA1I) | Cav3 | - |
| 55 | `MAR_ORAI_CALCIUM` | store-operated calcium entry through ORAI channels (single ion (Ca2+)) | **ORAI** (ORAI1, ORAI2, ORAI3) | ORAI | - |
| 56 | `MAR_ENAC_SODIUM` | sodium entry through epithelial sodium channels (single ion (Na+)) | **ENaC** (SCNN1A, SCNN1B, SCNN1D, SCNN1G) | ENaC | - |

**The same-pore rows** (a population on more than one reaction; one weight per population by 37a (iv)):

| Population | Reactions | Basis |
|---|---|---|
| SLC26A7; SLC26A9 (chloride pore) | `MAR06058`, `MAR06534` (pore node) | the same two genes; each a channel by UniProt and TCDB (TCDB names SLC26A9 exchanger first) |
| K_ATP Kir6.1 | `MAR05433`, `RCT_1296024`, `RCT_1369017` | KCNJ8 with SUR1 or SUR2; the three reactions differ in the SUR listed, not in the pore |
| K_ATP Kir6.2 | `MAR05433`, `RCT_1296024`, `RCT_1369017` | KCNJ11 with SUR1 or SUR2 |
| 5-HT3 | `RCT_9648983`, `RCT_975311` | every pore of both is built on HTR3A (UniProt, Guide) |
| AMPA | `RCT_399711`, `RCT_399712`, `RCT_420980`, `RCT_438037` | one co-assembling set GRIA1-4; the reactions are Reactome's calcium-permeable and calcium-impermeable forms written once for Na+ and once for Ca2+ or twice for Na+ |
| HCN | `RCT_1296043`, `MAR_HCN_CURRENT` | the same four genes; 9.112 already treats them as one |
| NALCN | `RCT_2730664`, `MAR_SODIUM_LEAK` (NALCN part) | one channelosome (UniProt, Guide) |
| Kainate | `RCT_451310`, `RCT_451311` | edited and unedited forms of the same subunits |
| Nicotinic, heteromeric | `RCT_622325`, `RCT_622326`, `RCT_629595` | ruled one unit (D1) |
| TRPA1 | `RCT_3295579`, `RCT_9701055` | homotetramer (UniProt) |
| TRPV1 | `RCT_3295579`, `RCT_9701141` | homotetramer (UniProt) |
| ANO1 | `RCT_2684901`, `RCT_9659568` | homodimer (UniProt; Sheridan 2011) |
| ENaC | `RCT_2672334`, `MAR_ENAC_SODIUM` | the same four genes and the same ion: one pore written twice (section 5, item 3) |

Those rows are complete for the populations of the strict column as built, and only for them. **Pores that a source
names across two of the column's populations, and that the table does not join** (tie-breaks 2 and 3 of section 2;
the first five cross two reactions, so by 37a (iv) each is a candidate same-pore row):

| Pair | Reactions | Statement | State |
|---|---|---|---|
| TWIK1 with TREK (KCNK1 with KCNK2) | `RCT_1299304`, `RCT_1296348` | UniProt, KCNK1: "In astrocytes, forms mostly heterodimeric potassium channels with KCNK2, with only a minor proportion of functional channels containing homodimeric KCNK1 (By similarity)" | crossing, not joined |
| TWIK1 with TASK (KCNK1 with KCNK3, KCNK9) | `RCT_1299304`, `RCT_1299318` | UniProt, KCNK1: "Interacts with KCNK3 and KCNK9, forming functional heterodimeric channels" | crossing, not joined |
| TRESK with TREK (KCNK18 with KCNK2, KCNK10) | `RCT_1299338`, `RCT_1296348` | UniProt, KCNK18: "Heterodimer with KCNK2. Heterodimer with KCNK10" | crossing, not joined |
| Kir4.1/5.1 with Kir2 (KCNJ16 with KCNJ2) | `RCT_1296045`, `RCT_1296046` | UniProt, KCNJ16: "May form heteromers with Kir2.1/KCNJ2 (Probable)" | crossing, not joined |
| GABA_A-rho with GABA_A (GABRR1 with GABRA1) | `RCT_975449`, `RCT_975340` | UniProt, GABRR1: "Rho-1/GBRR1 subunits can also associate with alpha-1/GBRA1 subunits to form a functional GABAAR (By similarity)" | crossing, not joined |
| TRPV1 with TRPV3 | inside `RCT_3295579` (TRPV1 also on `RCT_9701141`) | UniProt, TRPV1: "Interacts with TRPV3 and may also form a heteromeric channel with TRPV3" | crossing, not joined |
| Kv2 with Kv10 and Kv11 (KCNB1 with KCNH1, KCNH2) | inside `RCT_1296127` | UniProt, KCNB1: "Heterotetramer with non-conducting channel-forming alpha subunits such as KCNF1, KCNG1, KCNG3, KCNG4, KCNH1, KCNH2, KCNS1, KCNS2, KCNS3 and KCNV1" | crossing, not joined; against the Guide (section 5, item 6) |
| Kv2 with Kv3 (KCNV2, KCNG3, KCNG4 with KCNC1) | inside `RCT_1296127` | UniProt, KCNC1: "Heteromultimer with KCNG3, KCNG4 and KCNV2 (By similarity)"; KCNV2: "Heteromultimer with KCNB1, KCNC1 and KCNF1" | crossing, not joined; against the Guide |
| K_ATP Kir6.1 with Kir6.2 | the three K_ATP reactions | Cui et al. 2001: "Kir 6.1 and Kir 6.2 readily coassemble to produce functional channels" (HEK293; section 6) | apart by ruling 1 |
| ANO1 with ANO2 | `RCT_2684901` | Tien et al. 2013: "TMEM16A coimmunoprecipitated with the more closely related homolog, TMEM16B" (recombinant) | apart by ruling 2 |
| alpha-7 with the heteromeric set (CHRNA7 with CHRNB2) | `RCT_629595` | UniProt, CHRNA7: "Can also form heteropentamers with CHRNB2, mainly found in basal forebrain cholinergic neurons" | apart by ruling (37a (v)) |
| TRPC1/4 with TRPC1/5 (TRPC4 with TRPC5) | `RCT_3295579` | UniProt, TRPC4: "Heterotetramer with TRPC1 and/or TRPC5"; Bröker-Lai et al. 2017 (section 6) | apart by ruling (37a (v)) |
| TRPC1/4 and TRPC1/5 with TRPC3/6/7 (TRPC1 with TRPC3, TRPC6, TRPC7) | `RCT_3295579` | Storch et al. 2012: "TRPC1 was shown to form functional heteromeric, receptor-operated channel complexes with TRPC3, -4, -5, -6, and -7" (HEK293, electrophysiology; section 6) | apart by ruling (37a (v)); against Hofmann 2002 and Bröker-Lai 2017 (section 6) |

**The exception this makes, and its reason.** 37a (iv)'s table is a table of which reactions are the same pore, and
by the record's own sources the astrocytic TWIK1/TREK1 pore sits on `RCT_1299304` and `RCT_1296348`. The table
nonetheless keeps Reactome's K2P families, and the other unruled crossings, as separate populations. The reason is
the pass's and no source's: joining by co-assembly makes TWIK1, TREK, TASK and TRESK one connected set of seven genes
(KCNK1, KCNK2, KCNK3, KCNK4, KCNK9, KCNK10, KCNK18) in which no source read names most pairs in one pore (none names
TASK with TREK or with TRESK), and the alternative that would follow the sources exactly, one population per named
pore with a subunit shared between them, is the form the rulings chose once, for TRPC1, and have not chosen for any
other family. So the eight unruled crossing rows are left as crossings for the owner (section 9, A and G), and the
count carries them as the difference between 98 and 89 (the five that cross two reactions take 98 to 93; TRPV1 with
TRPV3 and the two Kv rows take 93 to 89, section 3).

No source read supports any pair of reactions as one pore beyond the same-pore rows and these crossings. Overlapping
catalysts that are **not** one pore: KCNJ10 and KCNJ16 on `RCT_1013020` (GIRK entity; removal ruled) and
`RCT_1296045`; KCNJ2, KCNJ4, KCNJ12 on `RCT_1013020` and `RCT_1296046`; ABCC8 and ABCC9 across the K_ATP reactions
(regulatory, shared by both pores).

## 5. Found on the way, bearing on rulings (nothing here is ruled or changed)

1. **The Tweety proteins may not be pores (`RCT_2744242`, `RCT_2744349`).** UniProt (TTYH1, TTYH2, TTYH3):
   "Calcium-independent, swelling-dependent volume-regulated anion channel (VRAC-swell)". TCDB 1.A.48, family text:
   "These TTYH structures seem to lack ion conducting pathways, and channel activity was not observed. Li et al. 2021
   suggested that TTYHs are not pore forming subunits of anion channels" (mouse TTYH2 and TTYH3, cryo-EM), and of
   Sukalskaia et al. 2021 (human TTYH1-3): "As none of the proteins shows attributes reminiscent of an anion channel,
   the authors revisited functional experiments and did not find an indication of ion conduction." 37a (vi) asks that
   each disagreement between TCDB's entry text and UniProt be recorded beside its gene; this one puts two of the 56
   pore reactions in question. Neither structural paper, nor the paper UniProt's description rests on, was read here.
2. **ANO6's entry text (the residue's TCDB item).** TCDB 1.A.17.1.4 opens "Anoctamin-6 (ANO6: TMEM16F) Ca 2+
   -dependent phospholipid scramblase (flippase)", then: "It is an essential component of the outwardly rectifying
   chloride channel"; "It has also been reported to be an anion channel with delayed Ca 2+ activation ( Adomaviciene
   et al. 2013 ) as well as a Ca 2+ -activated cation channel with activity that is required for lipid scrambing (
   Yang et al. 2012 ). However, Suzuki et al. ( 2013 ) showed that TMEM16F is a Ca 2+ -dependent phospholipid
   scramblase ... but lacks calcium-dependent chloride channel activity"; and "also functions as a largely
   non-selective ion channel". UniProt Q4KMQ2 opens with a nonselective cation channel. So both sources 37a (vi)
   names record a channel whose ion is disputed, and neither supports the chloride-only unit `RCT_2684901` gives it.
   The ruling keeps ANO6 as a chloride population "on the reading that it is a channel that also scrambles"; what was
   read does not contradict "a channel", it does not support "chloride".
3. **ENaC is on the list twice.** `RCT_2672334` (Reactome) and `MAR_ENAC_SODIUM` (curated) have the same four
   catalysts and both move Na+ inward, each with its own conductance edge of +24.56 mV on the 6 December build. By
   37a (iv) they are one population and share one weight. Whether ENaC sits on a central cell class was examined by
   no pass, this one included; SCNN1B, SCNN1D and SCNN1G reach 1 TPM in a GTEx brain tissue and SCNN1A does not
   (0.22).
4. **K2P pores that sources name span two reactions.** UniProt O00180 (KCNK1): "In astrocytes, forms mostly
   heterodimeric potassium channels with KCNK2, with only a minor proportion of functional channels containing
   homodimeric KCNK1 (By similarity). Interacts with KCNK3 and KCNK9, forming functional heterodimeric channels";
   KCNK18 "Heterodimer with KCNK2. Heterodimer with KCNK10"; the Guide: "Some of the K2P subunits can form
   heterodimers across subfamilies (e.g. K2P3.1 with K2P9.1)". So the six K2P reactions are not closed under
   co-assembly: the astrocytic TWIK1/TREK1 pore belongs to both `RCT_1299304` and `RCT_1296348`. The table keeps
   Reactome's six families and records the crossings in the partner column. Also in `RCT_1299304`: KCNK6, whose
   currents UniProt places "at the membranes of the endolysosomal system", and KCNK7, "No channel activity observed in
   vitro as protein remains in the endoplasmic reticulum".
5. **Bestrophins do not co-assemble, on one database statement.** TCDB 1.A.46: "Using single-molecule subunit
   analysis, Bharill et al. 2014 found that human Best1, 2, 3 and 4 each preferentially self-assembles into a
   homotetrameric channel. Thus, despite considerable conservation among human Bests, hBest1 has little or no
   interaction with other hBests or mTMEM16A." (Bharill et al. 2014 was not read; the same page and UniProt give a
   pentamer for the stoichiometry.) At the strict grain `RCT_2744361` is four populations.
6. **Cross-subfamily Kv statements in UniProt against the Guide.** UniProt lists KCNH1 and KCNH2 among the
   "non-conducting" partners of KCNB1 and KCNC1 as a partner of KCNV2 ("By similarity"); the Guide: heteromers "can
   only be formed within subfamilies". Recorded beside Kv2; not settled.
7. **Catalysts that are not channel subunits.** `RCT_432164` (NMDA): ACTN2, CAMK2A, CAMK2B, CAMK2D, CAMK2G, DLG1,
   DLG2, DLG3, DLG4, LRRC7, NEFL. `RCT_451311` (kainate): CALM1, DLG1, DLG3, DLG4, NCALD. `RCT_975340`: ARHGEF9.
   `RCT_1013020` (GIRK): GABBR1, GABBR2 and 17 G beta and gamma genes (GNB1-5, ten GNG genes and GNGT1-2), the
   gating partners and not the pore. They take no part in a population; whether they stay catalysts of a pore node
   is No. 51 of the 7 December sheet.
8. **ASIC5** (`RCT_2671885`) is by UniProt a bile acid-gated sodium channel of bile-duct epithelium that "Forms
   homotrimeric channels", with no heterotrimer with ASIC1-3 named, and 0.02 TPM in brain. ASIC4 is not a catalyst.
9. **Brain expression at the strict grain** (a measurement on the pinned GTEx v10 median table, maximum over its 13
   brain tissues, read 12 December 2026; not a graph, and not the any-region rule of 37b, which also reads HPA): 18
   strict populations have no pore gene at 1 TPM: SLC26A7 (0.12), TRPM5 (0.06), alpha-7 (CHRNA7 0.36), TRPA1 (0.07),
   TRPM8 (0.11), TRPV4 (0.34), ClC-1 (0.25), BEST2 (0.13), GABA_A-rho (at most 0.56), Kv1.8 (KCNA10 0.0), TRESK (0.19),
   TALK (at most 0.54), ASIC5 (0.02), Nav1.4 (0.27), Nav1.5 (0.80), Nav1.8 (0.01), Nav1.9 (0.41), Cav1.1 (0.50). At
   the reaction grain most of these are hidden inside a family whose other members are expressed. TRPA1, the rho
   receptors, TRESK and TALK are the four the 7 December amendment already examined; alpha-7 and TRPA1 are kept by
   their own rulings.
10. **An engineering point for the session:** 53 of the 260 catalyst genes have an empty `brain_median_tpm_max` in
    `item37a_pore_reactions_2026-12-06_catalyst_genes.csv` although the pinned GTEx file holds a value for each (KCNK1
    145.9, KCNH3 118.5, KCNJ6 8.5, TRPV2 7.4, ANO6 5.4). Every non-empty value in that table agrees with the file.
    Why the gene nodes carried no value on that scratch build was not looked into.
11. **A wrong PMCID in the 27 November report**: it gives PMC5599801 for Bröker-Lai et al. 2017; that is another
    paper (Katsyuba and Auwerx, EMBO J 2017). The paper is PMC5599800 (PubMed's converter for PMID 28790178). Cui et
    al. 2001's DOI in the 27 November table, 10.1073/pnas.98.2.729, is not wrong. Three renderings: PubMed's record
    for PMID 11136227 gives doi 10.1073/pnas.98.2.729, with 011370498 as the publisher's item identifier; NCBI's PMC
    ID converter and the PMC article page give 10.1073/pnas.011370498; and Crossref answers the second with a
    redirect to the first, whose record is this paper (the mechanical check's saved page). Both reach the paper, and
    the canonical DOI is 10.1073/pnas.98.2.729. Until the mechanical check of 12 December 2026 this item called the
    27 November DOI a wrong identifier; that was this pass's error. The CSV's labels for Cui carry the second form.

## 6. The residue, item by item

| Item | State after this pass |
|---|---|
| Full text, Cui et al. 2001 (K_ATP) | **Read** (PMC14656). HEK293 stable lines; co-immunoprecipitation in both directions with isoform-specific antisera; dominant negatives at 1:1 give "a potent suppression of current" and do not touch Kir2.1; single channels show "five distinct populations"; a dimeric Kir6.1-Kir6.2 construct with SUR2B has an intermediate conductance. Its only statement about brain is an inference in the discussion: "in brain and, in particular, smooth muscle, there seems to be significant heterogeneity in the measured single-channel conductance". Recording temperature not stated in the text read. Recombinant; human-cell line; no neuron. |
| Full text, Seharaseyon et al. 2000 (K_ATP) | **Not read.** No PMCID. `www.jbc.org` refused the reader by its robots file (12 December 2026, 19:50 UTC; the request went to another article's address, and the paper's own is disallowed as well, section 11); respected. A Consensus full-text read would be permitted only once an Opus check finds an open licence entry in Crossref for 10.1074/jbc.275.23.17561; not done here. Held as abstract. |
| Full text, Pountney et al. 2001 (K_ATP) | **Not read.** No PMCID; the journal is on the publisher platform that refused the two requests above, so it was not requested. Held as abstract. |
| Full text, Bröker-Lai et al. 2017 | **Read** (PMC5599800). Knockout-controlled affinity purification with quantitative mass spectrometry on membrane fractions of mouse whole brain and hippocampus. "Thus, TRPC1/4/5 channels may form ternary assemblies (TRPC1‐C4‐C5), as well as heteromers from two distinct subunits (TRPC1‐TRPC4, TRPC1‐TRPC5, TRPC4‐TRPC5). The formation of TRPC homomeric channels cannot be excluded by the results of the MS analysis either." Native, mouse. |
| Full text, Hofmann et al. 2002 | **Read** (PMC124253). HEK293; four approaches (cotrafficking, dominant negatives, FRET, co-immunoprecipitation). "TRPC1 has the ability to form channel complexes together with TRPC4 and TRPC5" and "All other TRPCs exclusively assemble into homo- or heterotetramers within the confines of TRPC subfamilies". Recombinant. |
| Full text, Storch et al. 2012 | **Read** (PMC3271006). HEK293 transfected with human TRPC1, TRPC3, TRPC6, TRPC7, mouse TRPC5 and rat TRPC4β1 with the M5 receptor; TRPC1 with TRPC3, -6 and -7 is shown by changed rectification and calcium permeability on co-expression, not by biochemistry; the native part is an immortalised mouse GnRH neuron line (Gn11) "endogenously expressing TRPC1, -2, -5, and -6", where TRPC1 knockdown raises calcium permeability. The disagreement with Hofmann 2002 and Bröker-Lai 2017 on TRPC1's partners stands; the one native-brain source sides with Hofmann. |
| Full text, Tien et al. 2013 | Read on 28 November (PMC3631655); carried. |
| Köhler et al. 1993 in full | **No permitted route found.** No PMCID; `www.cell.com` refused the reader by its robots file (19:50 UTC); the publisher's archive is not an open licence, so the Consensus route does not apply; `data/raw/owner_supplied` holds two unrelated PDFs. The owner's copy is needed again if the paper is to be read. The direction is fixed without it by Egebjerg and Heinemann 1993, Burnashev et al. 1995 and the Guide (28 November). |
| Second source for Kir6.1 on mural cells and astroglia | Closed on 28 November (Sancho 2022; Hu 2019, Jansen 2005). Added here: Hosford et al. 2019 (full text by Europe PMC), "K IR 6.1 (KCNJ8) ... is highly expressed in brain contractile cells (vascular smooth muscle cells and pericytes)"; Ando et al. 2022 (abstract). Sancho 2022 read in full (author manuscript). |
| A quotation for the ranking "mural cells, then astroglia" | **None exists in any source read**; a measurement does (section 7). |
| TCDB entry text, SLC26 members | Closed on 28 November for SLC26A2, A7, A8, A9. |
| TCDB entry text, ANO6 | **Read** (section 5, item 2). |
| Second sources for ORAI, Nav, Cav, GABA_A | Closed on 28 November from the pass's own pages (the Guide for ORAI, Nav, Cav; UniProt P14867 for GABA_A); carried into the CSV. Cav3.1, Cav3.2 and Cav3.3 have no UniProt assembly statement of their own; their rows rest on the Guide's general sentence. |
| Nax's own composition (single source on 28 November) | Closed by the Nax record of 8 December (Noland et al. 2022 read in full there). |
| Parsons and Hirasawa 2010 (Kir6.1 with SUR1 in orexin neurons) | Abstract only. The PMC page answered a check that the visitor is human (refusal, respected); the PubMed connector's full-text tool returned "PMC sent no full text"; Europe PMC's XML timed out once and answered HTTP 500 twice (transient; section 11). |

## 7. Kir6.1's reason, "mostly non-neuronal (mural cells, then astroglia)" (No. 49)

**What sources say.** Each location has two or more laboratories (28 November). No source read compares the two in
words. The nearest: Sancho et al. 2022, "Existing single-cell RNA sequencing data for mouse brain vascular cells
indicate that both cECs and pericytes—especially the latter—express the genes Kcnj8 and Abcc9"; Hosford et al. 2019,
"highly expressed in brain contractile cells (vascular smooth muscle cells and pericytes)"; Thomzig et al. 2005
(abstract), "Kir6.1-like immunolabeling is restricted to astrocytes ... in most areas of the rat brain and very weak
or absent in neurons"; Hu et al. 2019 (abstract), "prominently expressed in astrocytes". The vascular papers do not
mention astroglia and the astroglial papers do not mention mural cells. One neuron class is reported to carry it:
orexin neurons (Parsons and Hirasawa 2010, abstract).

**What can be measured.** The pinned HPA single-nucleus table (`data/raw/hpa/rna_single_nuclei_cluster_type/`,
SHA-256 `b24e46d4...`; human brain nuclei, 48 cluster types, nCPM; read 12 December 2026; a raw file, not a graph)
gives for KCNJ8: pericytes 90.1; vascular smooth muscle cells 15.9; choroid plexus epithelial cells 13.8; forebrain
projection neurons 5.1; astrocytes 3.9; vascular endothelial cells 3.5; ependymal cells 3.1; fibroblasts 3.1; Bergmann
glia 2.6; Purkinje cells 2.4; dopaminergic 2.1; orexinergic 0.0. For KCNJ11 the highest value is 6.4 (cerebellar
granular cells) and the fourteen highest types are all neuronal; pericytes 0.3, astrocytes 0.7. ABCC9: pericytes 468.3,
ependymal cells 187.6, astrocytes 103.6. ABCC8: Purkinje cells 152.7, astrocytes 50.1.

**What that supports, and its limits.** In human nuclei, by one method across all cell classes, Kir6.1's transcript
is mural first by a factor of 23 over astrocytes, and astrocytes are not second: choroid plexus epithelium and one
neuronal type are at or above them. This is nuclear mRNA; the rat immunolabelling of Thomzig et al. is protein, and
the two need not agree. The orexin finding (mouse, pharmacology and single-cell PCR by its abstract) is not seen in
the human orexinergic cluster (0.0), which may be species, method or cluster size. So: "mostly non-neuronal" and
"mural cells first" are supported, by a measurement and by the vascular literature; "then astroglia" is supported by
the rat protein literature and not by the human transcript ranking; and a neuronal exception is reported in one
laboratory. Options for the wording are in section 9.

## 8. Measured, inferred, not settled

- **Measured in this pass:** the GTEx brain maxima for the 197 pore genes; the HPA single-nucleus values for the four
  K_ATP genes.
- **Counted from the table, and dependent on its choices:** 56 and 98 with their node and same-pore figures. 98 holds
  only under the tie-breaks of section 2; 53, 84, 89 and 92 are the same arithmetic under the other rules of section
  3. None of these is a measurement of anything outside the table.
- **Read and quoted:** every co-assembly statement in the CSV; the methods of the four full texts; TCDB's three
  family pages.
- **Inferred:** that the 17 November table was at the reaction grain (52 + 4 = 56).
- **Not settled by any source read:** whether Kir6.1 and Kir6.2 share a pore in any central cell; whether ANO1 and
  ANO2 co-assemble in native tissue (one recombinant source); whether the Tweety proteins conduct; ANO6's ion; whether
  KCNA3, KCNA10, KCNC4, KCNH3, KCNH4, KCNH8 and KCNJ14 co-assemble within their subfamilies (the sources read name no
  partner); a ClC-1/ClC-2 heteromer (reported in the literature, not read); whether ENaC, ASIC5, the bestrophins, the
  ClC-K channels, Kir1.1 or the K2P members below 1 TPM sit on a central cell class; why Köhler 1993's abstract reads
  the other way.

## 9. Options for the owner (nothing is ruled here)

**A. The grain of a population (decides No. 48's number).** A grain settles two things, and an option can be the
more physiological on one and not on the other: **what a node is** (which subunits it holds), and **what the node
weighs** at `VM_c` while 37a (vii)'s interim gives each population one counted unit. No option below is the closest
to physiology on both, so none carries that label outright; each says which part is the physiological one.
- (a) Reaction grain with the ruled splits: 56. *What a node is:* Reactome's family, a database convention; most
  nodes hold subunits that never share a pore (nine Nav alpha subunits in one). *What it weighs:* one unit per
  family whatever its number of paralogues, except in the families the rulings split. A mixed method across
  families.
- (b) The finer grain everywhere: 98 as the table is built; 89 or 84 if the named crossings join; more than 98 on
  ruling 1's standard (section 3). It is one method only once one of those rules is chosen and applied to the ruled
  families too. *What a node is:* closer to physiology than (a) or (c), since a node holds only subunits that a
  source names together; with the limits that a unit is a connected set and not always one pore (coarser in the
  chains, tie-break 5; finer where a named crossing is not joined, tie-break 3). *What it weighs:* not shown to be
  closer, and on what was read further from it. Under the counted unit a family's weight at `VM_c` becomes
  proportional to its number of non-assembling paralogues (Kv thirteen units, Nav nine, Cav1 four, the TRP reaction
  twelve as now), and no source read says a membrane's conductance scales with the number of paralogues. Units
  would fall on pores with no central evidence: four of the nine Nav units are below 1 TPM in every GTEx brain
  tissue (SCN4A 0.27, SCN5A 0.80, SCN10A 0.01, SCN11A 0.41), as are Cav1.1 (0.50) and Kv1.8 (KCNA10 0.00); and
  `RCT_1299304` would carry three units, one for KCNK6, whose currents UniProt places "at the membranes of the
  endolysosomal system", and one for KCNK7, "No channel activity observed in vitro as protein remains in the
  endoplasmic reticulum". So (b) is the physiological option for what a node is, and only together with G: 37a
  (iii) applied at the same grain. Taken without G it puts weight on pores with no central evidence, which (a) and
  (c) do not add.
- (c) Reaction grain everywhere, undoing the anoctamin and K_ATP splits: 53 (Nax, alpha-7 and the TRP populations
  still apart). One method. *What a node is:* the least physiological of the three, one node for subunit sets that
  never share a pore. *What it weighs:* one unit per family with no multiplication by paralogue count; that is not
  sourced as proportional to conductance either, being the interim whose stated reason is coverage, but it adds no
  weight for a muscle or epithelial paralogue.
- A physiological weight at any grain needs sized conductances, which 37a (vii) records as well sourced for "2 to 4
  of 47 populations". Until then the choice is between a node that is not a pore, (a) and (c), and a weight
  multiplied by paralogue count, (b), which G limits to the paralogues with central evidence. Which error is the
  smaller at `VM_c` was not measured: no v5 graph exists to measure it on.
- Under any of them 37a (vii) needs a dated note replacing "47", and the rulings draft's "52" is history.

**B. The Tweety reactions** (`RCT_2744242`, `RCT_2744349`): (a) keep as chloride pores on UniProt, flagged with
TCDB's disagreement; (b) a Fable pass reads Li et al. 2021, Sukalskaia et al. 2021 and the paper behind UniProt's
description before the build relies on them; (c) remove them as pores now on the two structural papers TCDB cites.

**C. ANO6** : (a) leave the ruling as it is, with TCDB's entry text recorded beside it; (b) a pass sources its ion
selectivity before it carries a chloride unit.

**D. ENaC written twice:** one population and one weight for `RCT_2672334` and `MAR_ENAC_SODIUM` (what 37a (iv)
already implies), or one of the two reactions dropped; and whether a pass examines ENaC's central cell class.

**E. No. 49, Kir6.1's reason:** (a) leave it; (b) reword to what is supported, for example "mostly non-neuronal:
mural cells first (human single-nucleus mRNA, HPA; mouse functional and expression studies), astroglia by rat
immunolabelling; orexin neurons carry it in one report"; (c) drop the ranking. The measurement of section 7 supports
(b) over (a).

**F. No. 50, kainate:** the full text of Köhler 1993 is not obtainable by a permitted route; closing on the three
sources that agree (option (a) there) needs nothing more, and option (b) needs the owner's copy again.

**G. The K2P crossings and the members with no plasma-membrane or no brain evidence** (KCNK6, KCNK7, ASIC5, Kv1.8,
ClC-1, Nav1.4, Cav1.1 and the others of section 5, item 9): whether 37a (iii) is applied at the strict grain, which
is what would take a muscle or epithelial pore out of a neuronal reaction's count, and without which option A (b)
weighs such pores (A above); and whether the crossing pores of section 4 (the astrocytic TWIK1/TREK1 pore first) are
joined, kept as crossings, or made populations of their own as TRPC1/4 and TRPC1/5 were.

## 10. Works relied on (for the Opus steps: licence checks and `docs/references.bib` entries)

Read or re-read in this pass:

| Work | Identifier | Copy read |
|---|---|---|
| Cui Y, Giblin JP, Clapp LH, Tinker A. PNAS 2001;98:729-734 | PMID 11136227; PMC14656; doi 10.1073/pnas.98.2.729 (canonical, PubMed's record; PMC prints 10.1073/pnas.011370498, which redirects to it: section 5, item 11) | full text, PMC article page, saved `22781e01...` |
| Hofmann T, Schaefer M, Schultz G, Gudermann T. PNAS 2002;99:7461-7466 | PMID 12032305; PMC124253; doi 10.1073/pnas.102596199 | full text, PMC page, saved `fcaad730...` |
| Storch U et al. J Biol Chem 2012;287:3530-3540 | PMID 22157757; PMC3271006; doi 10.1074/jbc.M111.283218 | full text, PMC page, saved `1f215989...` |
| Bröker-Lai J et al. EMBO J 2017;36:2770-2789 | PMID 28790178; PMC5599800; doi 10.15252/embj.201696369 | full text, PMC page, saved `54b807a0...` |
| Sancho M et al. Sci Signal 2022;15:eabl5405 | PMID 35349300; PMC9623876; doi 10.1126/scisignal.abl5405 | author manuscript, PMC page, saved `5f253edb...` |
| Hosford PS et al. J Cereb Blood Flow Metab 2019;39:2089-2095 | PMID 29862863; PMC6775590; doi 10.1177/0271678X18780602 | full text, Europe PMC XML, saved `f96cb396...` |
| Ando K et al. Dev Cell 2022;57:1383-1399 | PMID 35588738; doi 10.1016/j.devcel.2022.04.019 | abstract, Europe PMC record, saved `4f6146f9...` |
| Parsons MP, Hirasawa M. J Neurosci 2010 | PMID 20554857; PMC6634592; doi 10.1523/JNEUROSCI.5741-09.2010 | abstract, Europe PMC record, saved `3c857b79...` |
| Seharaseyon J et al. J Biol Chem 2000;275:17561-17565 | PMID 10837494; doi 10.1074/jbc.275.23.17561 | abstract, Europe PMC record, saved `5f25b06a...` |
| Köhler M, Burnashev N, Sakmann B, Seeburg PH. Neuron 1993;10:491-500 | PMID 7681676; doi 10.1016/0896-6273(93)90336-p | abstract, Europe PMC record, saved `16926aba...` |
| Egebjerg J, Heinemann SF. PNAS 1993;90:755-759 | PMID 7678465; PMC45744; doi 10.1073/pnas.90.2.755 | abstract (the PMC page holds page images), saved `5a9e59c8...` |
| Burnashev N, Zhou Z, Neher E, Sakmann B. J Physiol 1995;485:403-418 | PMID 7666365; PMC1158001; doi 10.1113/jphysiol.1995.sp020738 | abstract (page images), saved `8e30d562...` |
| UniProtKB, reviewed human entries, 144 genes | accessions in the CSV | REST, eight files saved 12 December 2026 |
| TCDB 1.A.17.1, 1.A.46, 1.A.48 | family and entry pages | saved `206e4f55...`, `3f421e55...`, `eaacfc7a...` |

Carried from the passes of 27 and 28 November (copies in that pass's folder, quotations verified there): Alexander et
al. 2023, Concise Guide (PMC11339754; doi 10.1111/bph.16178); UniProtKB for 116 genes; Tien et al. 2013 (PMID
23576756; PMC3631655); Sheridan et al. 2011 (PMID 21056985); Pountney et al. 2001 (PMID 11448141); Teramoto et al.
2009 (PMID 18945825); Strübing et al. 2001 (PMID 11301024); Thomzig et al. 2005 (PMID 15739238); Hu et al. 2019
(PMID 31288070); Jansen et al. 2005 (PMID 16393152); Bondjers et al. 2006 (PMID 16807374); Kim et al. 2005 (PMID
15591059); Ousingsawat et al. 2012 (PMID 21809345); TCDB 2.A.53.2 entries; and the Nax record of 8 December for
Noland et al. 2022. Named by TCDB and **not read**: Bharill et al. 2014; Li et al. 2021; Sukalskaia et al. 2021;
Suzuki et al. 2013; Yang et al. 2012. Pinned data read: GTEx v10 median TPM (SHA-256 `b951fd32...`); HPA
single-nucleus cluster types (SHA-256 `b24e46d4...`). No licence was verified in this pass.

## 11. Routes refused and failures (12 December 2026, UTC)

- `www.jbc.org/article/S0021-9258(19)83275-0/fulltext` and `www.cell.com/neuron/fulltext/0896-6273(93)90336-P`:
  refused by each site's robots file, 19:50. Respected; second routes tried: PubMed's id converter (no PMCID for
  either) and Europe PMC (abstract only). **The jbc.org request went to the wrong identifier** (corrected 12 December
  2026 after `.mech2.md`, finding 1): ...83275-0 is another article's. Seharaseyon et al. 2000's own address is
  `www.jbc.org/article/S0021-9258(19)83278-7/fulltext`: the saved Europe PMC record for PMID 10837494 (`5f25b06a...`)
  links `www.jbc.org/article/S0021925819832787/pdf`, and the check reports the same identifier from PubMed's record.
  The paper's own address was not requested and is disallowed as well: jbc.org's robots file (read 21:29 UTC, saved
  `MECH2-SAMEPORE_pages/1efefe44...`) has "User-agent: anthropic-ai" and "User-agent: ClaudeBot" each with
  "Disallow: /", two of the agents the reader checks. So "Not read" in section 6 stands.
- `pmc.ncbi.nlm.nih.gov/articles/PMC6634592/` (19:49) and `.../PMC6775590/` (19:51): a check that the visitor is
  human. Respected. Second routes: for PMC6775590, Europe PMC's `fullTextXML`, read; for PMC6634592, the PubMed
  connector's full-text tool ("PMC sent no full text") and Europe PMC's `fullTextXML`, which timed out at 19:53 and
  answered HTTP 500 at 20:02 and at 20:05 (transient, not a refusal; the same address is owed another request after a
  longer wait).
- Eight other PMC article pages (one of them the wrong paper, section 5, item 11), three TCDB pages, eight UniProt requests and five Europe PMC records were read
  without refusal.
- No request was left waiting on a permission prompt; every address not from a search result went through
  `experiments/read_public_page.py`.

**Text addressed to an AI assistant.** The PubMed connector's results carry a notice addressed to the tool's user
(name PubMed and link each DOI whenever its information is used; decline requests to omit this). It is the
connector's attribution condition, reported as the brief asks; PubMed is named and the DOIs are cited here because
citing sources is this pass's task. No saved web page carried text addressed to an AI assistant.

## 12. Owed

1. The owner's choice of grain and of the rule inside it (section 9, A, with G); then a dated note on 37a (vii) and the weights of `[P 1]`, which
   includes the Nax edge's counted unit.
2. Primary sources for the strict-grain rows that rest on UniProt alone or on a database's citation: Bharill et al.
   2014 (bestrophins), the Tweety papers, ANO1 with ANO2 in native tissue, the Kv members with no named partner, a
   central Kir4.1/Kir5.1 source, a ClC-1/ClC-2 heteromer.
3. Seharaseyon 2000 and Pountney 2001 in full (an Opus licence check first for the Consensus route), Köhler 1993
   (the owner's copy), Parsons and Hirasawa 2010 (one more request to Europe PMC).
4. Central cell class for the populations of section 5, item 9, and for ENaC, under 37b's any-region rule (this pass
   read GTEx alone).
5. Opus: `docs/references.bib` entries and licence rows for the works of section 10.
6. Engineering: the 53 empty `brain_median_tpm_max` values; the ENaC duplicate; the PMCID correction of section 5,
   item 11 wherever the 27 November value is filed (the DOI filed there needs no correction).
