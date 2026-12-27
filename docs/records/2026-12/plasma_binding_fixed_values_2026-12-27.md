# Plasma binding (item 37j): what stands in place of its three learned values

Class: record. Recorded 27 December 2026. Append only.

**Filing note.** This is a Fable pass for decision 9.191 (`docs/open_decisions.md:301`), read at commit 3eb2d8f4.
The owner, asked whether the values the session placed under that ruling stay at their start values with any sourced
spread propagated, answered "Put each to a fable pass please". This pass takes amendment item 37j, plasma binding,
and its three learned values: (a) the learned charged fraction, (b) the three shared parameters for albumin's
affinity between microspecies, (c) the carrier share's offset per medication. For each it was asked what the
physiology loses if the value is no longer learned from the labels, and whether a sourced point, a sourced range
propagated through the calculation, or learning should stand in its place. **It finished, with one part of (c) not
measurable on this disk**: the table of sourced shares the comparison needs is not in the repository and its main
source is closed (section 3.2). Nothing here is ruled; each recommendation is the owner's to take. The progress log
is `plasma_binding_fixed_values_2026-12-27.progress.md`; saved pages are under
`data/raw/public_pages/fable_2026-12-27/plasma_binding_fixed_values/` (not in git).

Every claim below is a quotation from a source with its address, saved copy and SHA-256, a reading of the repository
with path:line, or marked **needs further sourcing**. Arithmetic by this pass is written out and marked as such.

## 0. What holds for all three

- **None of the three is built.** The code builds a categorical edge per named carrier and nothing finer:
  `mechanistic_pathway_learning/graph/drug_entry_nodes.py:13`, "one sequestration edge, relation sequesters, sign
  -1". No share, charged fraction, microspecies parameter or offset exists in code. So each recommendation removes a
  build, not a trained parameter.
- **Their inputs are not in any config.** `docs/records/2026-12/method_comparison_half_widths_2026-12-12_inventory.md:202-208`:
  the `[P n]` values are "not yet in any config of this worktree, so nothing can be counted", and it lists "`[P 14]`
  every carrier identity, share, free fraction and acid dissociation constant".
- **The earlier passes' tables are not on this disk.** Item 37j and the rulings draft name
  `sequesters_fu_2026-11-18.md`, `ion_state_sources_2026-11-19.md`, `zwitterion_2026-11-19.md`,
  `pka_temperature_2026-11-19.md` and `carrier_class_definition_2026-11-18.md` as session scratchpads
  (`docs/preregistration.md:3390`, "that session's scratchpad"); a search of the whole disk finds none of them. Their
  counts survive only as sentences in `docs/item37_rulings_draft_2026-11-13.md`, quoted below where used.
- **How many compounds need a share at all.** `configs/drug_plasma_carriers_v5.csv` holds 72 rows: carrier
  "albumin" 40, "orosomucoid" 15, "both" 17 (this pass's count of the `carrier` column). A share inside a carrier set
  is needed only where the set has two members, so for the 17 "both" rows.
- **The ground the owner gave** (`docs/open_decisions.md:280`, row 9.170): "learning a measured value inside bounds
  would spend a parameter to move away from the measurement"; a parameter outside the learned set "stays at the value
  it starts from, its sourced value where one is sourced". And item 37j (`docs/preregistration.md:3408-3409`): "The
  range shouldn't JUST be recorded. It needs to be included as either bounds on a learned param or propagated through
  a calculation".

## 1. (a) The learned charged fraction

### 1.1 How many compounds have constants that disagree, and by how much

- **One compound is named, in the repository's own record.** `docs/item37_rulings_draft_2026-11-13.md:1326-1328`:
  "Mianserin is the first case: its charged fraction is a learned parameter bounded by its pKa spread (7.1 to 8.4, a
  fraction of 0.21 to 0.84), seeded at the median of its sources (7.75 at 37 degrees C, fraction 0.55)." No second
  case is named anywhere this pass read. The two other disagreements the draft records were settled by a rule and
  carry no learned value: enalaprilat "takes the papers' value (7.84 to 8.02, two groups) over the manufacturer's
  single 7.6" (line 1329) and sufentanil "takes the direct 35 degrees C value (8.51, charged fraction 0.93) rather
  than the shifted room-temperature median (7.66)" (lines 1332-1333).
- **The count cannot be re-derived here.** The table behind "60 of 95 drugs with a sourced pKa, 28 measured" (line
  1048) is one of the scratchpads that is gone. So "one" is the number of cases named, not a verified count over the
  60. **Needs further sourcing**: the per-compound list of sourced constants, rebuilt as a committed file under
  `[P 14]`.
- **What this pass could check today, on the 17 "both" compounds.** PubChem's measured records (the host exception
  for "Dissociation Constants" under `/rest/pug_view`) were read for the 17 and for mianserin, addresses of the form
  `https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/<CID>/JSON?heading=Dissociation+Constants`. 15 of the
  18 answered HTTP 404, mianserin (CID 4184) among them. Three answered: donepezil (saved copy
  `pubchem/901e3a4e0813cfc3.txt`, SHA-256 901e3a4e0813cfc369deb3e74c512eb84d11ef310f3ed68c6c25ed0213b05117) with two
  lines deposited by ChEMBL, "9.08" and "9"; risperidone (`pubchem/a1f362a1613c8e8f.txt`, SHA-256
  a1f362a1613c8e8f0d5d62e42e6b8b4530567f98f3707136474688cdb812f682) with one ChEMBL line, "8.3"; prazosin
  (`pubchem/ef18107adfc7da15.txt`, SHA-256 ef18107adfc7da15dae846efd19ee53350ae2441b9bf567a78ab1daa74027254) with a
  DrugBank line only, which ruling I1 leaves unread. ChEMBL's licence is the verified row of `docs/data_sources.md:14`
  ("CC BY-SA 3.0 Unported, verified"). **So among the 17 compounds whose share could ever depend on a charged
  fraction, PubChem shows no disagreement: the widest is 0.08 units, on donepezil.** Brexpiprazole's CID (11978813)
  was supplied by this pass and its 404 leaves it unconfirmed.
- **Mianserin's spread was not re-verified.** PubChem holds no record; the second source tried, a PubMed search
  ("mianserin AND (pKa OR dissociation constant OR ionization)", 48 hits, first 10 abstracts read, saved as
  `pubmed_metadata_mianserin_pka_search.json`, SHA-256
  8f71d9a2594026e3c033cdd4b8f3b8569a10db62207c249e60f6ae7ba2c78a52) gave no abstract stating a measured constant for
  it. The 7.1 to 8.4 therefore rests on the draft's sentence. **Needs further sourcing**: the works behind 7.1 and
  8.4.
- **An inconsistency in the registered seed, found by arithmetic** (this pass's; cation fraction at pH 7.40 is
  1/(1 + 10^(7.40 - pKa))): 7.1 gives 0.33 and 8.4 gives 0.91, so the draft's "0.21 to 0.84" is 6.8 to 8.1, the
  printed spread after a shift of about -0.3, which is the temperature correction for an aliphatic amine the draft
  gives at lines 1089-1090 ("aliphatic amines -0.27 to -0.34"). But "7.75 at 37 degrees C, fraction 0.55" does not
  agree with itself: 7.75 gives 0.69, and 0.55 is a constant of 7.49. Either 7.75 is the room-temperature median and
  the words "at 37 degrees C" are misplaced, or the fraction is wrong. For the owner to know before any value of it
  is fixed.

### 1.2 Where the charged fraction enters, and what fixing it loses

- By item 37j the fraction does two things only (`docs/preregistration.md:3398-3402`): "a sourced member counts
  toward every class in proportion to those fractions", and "a fallback drug starts at the fraction-weighted mix of
  the class medians with nothing fitted". It does not enter a weight directly; the weight is "(1 - fu) times the
  carrier's share of the binding" (line 3388).
- **Mianserin is in neither role.** Its row is one carrier, not two: `configs/drug_plasma_carriers_v5.csv:29`,
  "CID100004184,mianserin,orosomucoid,database". With a carrier set of one there is no share to split, so no class
  mix is taken for it. And it is not a sourced member of a class: the draft says of the eleven near-boundary
  compounds, mianserin among them, "All eleven are in the label sets only, so no sourced member and no drug awaiting
  the fallback moves" (`docs/item37_rulings_draft_2026-11-13.md:1352`).
- **So the one learned charged fraction on record changes no computed weight** (this pass's reading of the two
  passages above). A parameter that changes no output receives no signal from the labels; it could not have been
  learned as built, and fixing it loses nothing.
- For a compound that is a fallback compound, the fraction moves the starting share between two class medians. The
  loss from not learning it is then at most the distance between those medians, and the labels would be asked to
  place one compound's ionisation, a quantity a titration measures directly. That is the case 9.170's sentence
  describes.

### 1.3 Recommendation for (a)

**Not learned; propagate.** The fraction is computed from the median of the measured constants by the rule already
registered ("the median of the measured aqueous values", `docs/preregistration.md:3409-3410`), and where sources
disagree the fraction at each end of the spread is carried through the class mix, as item 37j's second branch already
allows and as the temperature rule already does ("the within-group range riding with the fraction", line 3404).

- **What it costs the owner.** Nothing in the model's outputs today: the only compound it is registered for has one
  carrier. No build is lost that existed. One correction is owed first, the seed's 7.75 against 0.55 (section 1.1).
- **What it leaves owed.** The list of sourced constants as a committed file, so that "how many disagree" is a count
  and not a sentence; and the two works behind mianserin's 7.1 and 8.4.
- **Reason against keeping it learned.** One compound, no path to any output, and 9.170's ground.

## 2. (b) The three shared parameters for albumin's affinity between microspecies

### 2.1 What the registered text rests on

`docs/preregistration.md:3416-3417`: "at most three shared parameters carry how albumin's affinity differs between
forms, started at zero and bounded at plus or minus one log unit on measured shifts". The rulings draft names the
source (`docs/item37_rulings_draft_2026-11-13.md:1075-1076`): "bounded at plus or minus one log unit on Dargó et al.
2020's measured pKa shifts on binding". Neither text says which three differences the parameters are.

### 2.2 The source, read in full

Dargó G, Bajusz D, Simon K, Müller J, Balogh GT. Human Serum Albumin Binding in a Vial: A Novel UV-pH Titration Method
To Assist Drug Design. J Med Chem 2020;63(4):1763-1774. PMID 31995375, PMC7307925, doi:10.1021/acs.jmedchem.0c00046.
Read through the PubMed connector's full-text tool; saved as `pubmed_fulltext_PMC7307925_dargo2020.txt`, SHA-256
256752b7e4cf5301ddbd50467c91bb19ee1b593051d694df9e33f79a5c65a68e (the tool's text; equations, figures and
supplementary Table S1 are not in it). Licence: Crossref's record holds a version-of-record entry,
`https://pubs.acs.org/page/policy/authorchoice_ccby_termsofuse.html`, start 11 February 2020
(`https://api.crossref.org/works/10.1021/acs.jmedchem.0c00046`, saved `crossref/d77da611925693be.txt`, SHA-256
d77da611925693becede8f8ec27670e6e4b5cf6365c003a0e377496edd5d37b1). Peer reviewed (J Med Chem).

- **Conditions** (Experimental section): "ISA-water solutions containing HSA (33.3 μM, with a 1:1 nominal molar
  ratio of HSA and APIs)"; "ISA-water: 0.15 M KCl"; "All measurements were performed under a nitrogen atmosphere at
  T = 25.0 ± 0.1 °C."
- **How many shifts** (Table 2; this pass's count): 22 compounds with at least one shift measured, 31 ionisation
  centres in all. The values run from "0.00 ± 0.01" (metronidazole) to "1.00 ± 0.07" (lornoxicam, second constant).
  20 of the 31 are 0.10 or more and 11 are below. The median of all 31 is 0.16 and the median of the 20 at or above
  0.10 is 0.44 (this pass's arithmetic on the table's point values).
- **Direction.** "Among the studied drugs, pK_a_ shifts (from free to HSA-bound form) around or greater than 0.4
  units were observed for chloroquine [...], diclofenac [...], diflunisal [...], meloxicam [...], nitrazepam [...],
  phenylbutazone [...], piroxicam [...], and tenoxicam [...]. In each case, the pK_a_ shifted toward a more acidic
  value, favoring the deprotonated form of the APIs when bound to HSA." For the smaller shifts the text read does not
  state a direction.
- **Why, for the one base among the eight.** "We propose that in the case of CHQ, the deprotonated form is favored
  because ligand entry to both drug sites is hindered for the protonated form due to the repulsive interactions with
  the positively charged residue clusters at the entry points of the sites".
- **Not uniform within a class.** "in some cases (e.g., diazepam (DZP)), the results of UV-pH titration (ΔpK_a_ =
  0.09) contradicted the data from orthogonal methods (HSA binding, >90%)", which the authors put down to the binding
  site: diazepam's "protonatable nitrogen will not be able to directly interact with HSA".
- **What it does not hold.** None of the 17 "both" compounds is in Table 2. The word "zwitterion" does not occur in
  the text read. Which group each first and second constant belongs to is in Table S1, **not read**.

### 2.3 What a measured shift is, as a value for these parameters

A derivation, written out because the paper's equations 9 to 13 are images the saved text lacks. For an acid HA with
constant Ka in water, and albumin P binding the two forms with association constants K_HA and K_A, the titration
sees all of each form, free and bound: apparent Ka = Ka x (1 + K_A[P]) / (1 + K_HA[P]). So the measured shift is
pKa - pKa(apparent) = log10[(1 + K_A[P]) / (1 + K_HA[P])]. When K_A exceeds K_HA this is positive (toward a more
acidic value), it is smaller than log10(K_A / K_HA) at any finite [P], and it approaches that ratio only as both
forms become fully bound. The paper's own sentence agrees: the apparent values come "with shifts from pK_a_ values
that are proportional to the ratio of bound and unbound fractions".

So (this pass's reading): **each measured shift is a lower bound on the log ratio of albumin's affinities for the two
forms**, taken at 33.3 μM albumin and 25 °C, where plasma albumin is 15 to 23 times more concentrated ("albumin 35 to 50
mg/ml (500 to 750 micromolar)", the note of `smith2019pharmacokinetic`, `docs/references.bib:2702`; the division is
this pass's). Two things follow.

1. The registered bound of one log unit is the largest shift in Table 2 (1.00), so it bounds the apparent shift, not
   the affinity ratio the parameter stands for. The true ratio can exceed it.
2. The registered bound is symmetric, plus or minus, while every shift the paper gives a direction for points one
   way.

### 2.4 Does fixing at zero assert something the source contradicts

Yes, in direction. Zero says albumin binds a compound's protonated and deprotonated forms equally. In all eight
compounds where the paper states a direction, albumin favoured the deprotonated form, by an apparent 0.38 to 0.98
units; for the other twelve centres at or above 0.10 the text read gives a size and no direction. Zero is inside the
measured range only for the weak binders: the authors found "no change of pK_a_ values can be expected for APIs with
lower HSA binding (HSA% less than ∼40%)".

Are there enough shifts to fix three values? Enough to fix a direction and a range; not enough to fix three separate
numbers. The acids that bind (diclofenac 0.47, diflunisal 0.38, phenylbutazone 0.53, warfarin 0.41, sulindac 0.16,
furosemide 0.10) sit between 0.10 and 0.53, the two bases' second constants are 0.64 and 0.75, and the group
assignments that would sort the 31 centres into three kinds are in the unread Table S1. A second, independent source
of measured shifts was not found: **needs further sourcing** (this pass searched for the share table, not for a
second shift dataset; section 5).

### 2.5 What these parameters act on in the registered model

Only an ampholyte or zwitterion that takes a computed share. Under the rulings draft none does:
`docs/item37_rulings_draft_2026-11-13.md:1387-1388`, "There is no zwitterion class value. Each member takes its own
measured split, and a zwitterion with no measured split goes to sourcing". A measured split of the whole compound
already contains whatever linkage there is. And tiagabine, the one zwitterion among the 17 "both" rows
(`configs/drug_plasma_carriers_v5.csv:41`), was found "97 to 99 per cent zwitterion at pH 7.40 however its unknowns
are set" (draft line 1066), so it has one form to speak of. So, as with (a), no computed weight depends on these
three today (this pass's reading).

### 2.6 Recommendation for (b)

**Not learned; a sourced range propagated, one-sided, and not a point at zero.** The difference in albumin's
affinity between a compound's forms is carried as favouring the deprotonated form by 0 to 1 log unit, the range of
Dargó's 31 measured shifts, with the centre at their median for the centres that bind (0.44 over the 20 at or above
0.10; 0.16 over all 31, the owner's choice between them), one value shared by all three parameters until Table S1
sorts the centres by group. It is marked on the row as an apparent shift at 33.3 μM albumin and 25 °C, a lower bound
on the affinity ratio, from one laboratory.

- **Why not zero.** Zero asserts equal binding of the forms, which the only source the bound was taken from
  contradicts in direction in every case it describes. Under "the version closest to physiology is used", zero would
  need a stated justification.
- **Why not learned.** Three parameters shared across compounds, with no study compound whose computed share depends
  on them today, and an owner's reading rule against added learning in a data-sparse setting.
- **What it costs the owner.** No output changes today. The cost is honesty about the range: the upper end of 1 is a
  floor on the real ratio, not a ceiling, and the sheet would say so. If the owner prefers the registered start, the
  alternative is zero with the same one-sided range propagated, stated as an assumption of equal binding that the
  source's direction contradicts.
- **What it leaves owed.** Table S1 of Dargó et al. 2020 (which group each constant belongs to); a second source of
  measured shifts; the naming of the three differences, which neither registered text gives.

## 3. (c) The carrier share's offset per medication

### 3.1 What is registered

`docs/preregistration.md:3394-3395`: "an unsourced share is learned from the class median in log space with a
per-drug offset and a soft clamp, as 37h has it". Item 37h's form (`docs/preregistration.md:3306-3308`): "a pair with
no sourced value starts at the median of the sourced pairs of its class in log space, with a per-pair offset shrunk
toward the class value and a soft clamp to the class's sourced range whose strength is set by the evidence prior".
Throughout, y is "log10 of AAG binding over albumin binding" (`docs/item37_rulings_draft_2026-11-13.md:1391-1392`).

### 3.2 How far a class median misses a measured share: what can and cannot be said here

**The comparison the brief asks for cannot be computed on this disk.** It needs the sourced shares with each
member's class. `docs/exploration_queue.md:970` records that "28 of the 35 numeric shares come from one paper's
calculation on isolated proteins (McNamara and Meiman 2019, Table 3)". That table is in no repository file; its
bibliography note still reads "The table of shares was not retrieved" (`docs/references.bib:2689`), although the
draft says its transcription "is now verified digit for digit against the PDF" (draft line 1458). The PDF is not on
this disk. Three routes to the paper (doi:10.1016/j.xphs.2019.03.018, PMID 30905706) were tried and are closed:
PubMed's identifier converter returns no PMC id; Consensus's full-text tool answered "blocked: not open access,
retracted, or no open-access copy held"; OpenAlex gives "oa_status" closed with no repository copy (saved
`openalex/`, SHA-256 3c4ab0b599a87278f58f71179739170a6bf5596c7dcfc6d977e6d62fbb28c77e). Crossref holds only a
text-and-data-mining entry for it (`crossref/8f00aea094b119a9.txt`, SHA-256
8f00aea094b119a9bd03b8f5e08cdf83768760640498a1e9793e98a41a438205), so its licence is not an open one. A search for
an open table of measured splits by ion class (Consensus, 20 open results; PubMed) found none; the works read and set
aside are in section 5. **Needs further sourcing: the owner's PDF of McNamara and Meiman 2019, or the transcription
of its Table 3.**

What the repository and the labels it already quotes do show:

1. **The earlier pass measured the class as falling short.** `docs/item37_rulings_draft_2026-11-13.md:1048-1049`:
   "one sourced member, nelfinavir, moves cationic to neutral; the class still misses the bar, +0.23". The bar is the
   one item 37h's class was held to, "the 0.3 log10 bar (+0.34 overall [...])" (draft line 983). The record that
   defines the +0.23 is one of the lost scratchpads, so this pass reads it only as: the ion-state class did not earn
   the improvement the occupancy class was required to show.
2. **Among zwitterions the spread is about three log units.** Draft lines 1389-1391: "only levocetirizine (-0.99) and
   alvimopan (below -2.7) are well measured, and they lie nearly two orders of magnitude apart, which is too thin for
   a class value"; and argatroban "enters as a zwitterion member at y = +0.22" (line 1395). From +0.22 to below -2.7
   is more than 2.9 units (this pass's subtraction). Whatever single value stood for that class would miss a member
   by more than a log unit, which is the width of the registered bound in (b).
3. **Among bases the sign of y differs between members, in label sentences the repository already holds.**
   Donepezil (`configs/drug_plasma_carriers_v5.csv:19`): "Donepezil is approximately 96% bound to human plasma
   proteins, mainly to albumins (about 75%) and alpha1 -acid glycoprotein (about 21%) over the concentration range
   of 2-1000 ng/mL.", so y = log10(21/75) = -0.55 (this pass's arithmetic). Methadone (line 28): "In plasma,
   methadone is predominantly bound to α1-acid glycoprotein (85% to 90%)." Reboxetine (line 57): "Reboxetine is 97%
   bound to human plasma proteins (with affinity markedly higher for alpha 1 acid glycoprotein than albumin), with no
   significant dependence on the concentration of the drug." Donepezil and methadone are both bases that are mostly
   protonated at pH 7.40 by the constants PubChem holds: donepezil "9.08" and "9" (ChEMBL deposit, section 1.1);
   methadone "pKa = 8.94 (conjugate acid)" (HSDB line citing "Perrin DD; Dissociation constants of organic bases in
   aqueous solution. IUPAC Chem Data Ser, Buttersworth, London (1965)", so a single source by the work it cites;
   saved `pubchem/a719451513d62f23.txt`, SHA-256
   a719451513d62f2370b51b9379301001a7a3b499ae00ce0f5497284578dc2659). Reboxetine's constant was not found (PubChem
   404): **needs further sourcing**. So one member of the cationic class is carried mostly by albumin and another
   mostly by orosomucoid; a class median sits on one side of zero and misses the other member's sign.
4. **The qualitative rule holds in whole serum.** "Drug binding in sera deficient in lipoproteins, albumin or orosomucoid.", Br J Clin Pharmacol 1983 (PMID 6626414,
   PMC1427992, doi:10.1111/j.1365-2125.1983.tb02155.x; abstract only, the connector returned no full text; saved
   `pubmed_PMC1427992_pike1983.json`, SHA-256
   00ada132b03365bde5d2161c3dab89e1e17b1fcf3b06b1552e05eb7ef867bb1b; Crossref's entry is Wiley's terms, not an open
   licence): "Removal of orosomucoid did not affect the binding of the acidic and neutral drugs tested. A reduction
   in the binding of all the basic drugs tested was observed, especially for disopyramide whose binding almost
   disappeared." It gives the direction by class and no size.

So the answer to "how far does a class median miss" is: **by more than a log unit in the one class where three
members are on record, and by the sign of y between two bases; the typical miss in the cationic and neutral classes
is not measurable until Table 3 is back.**

### 3.3 What the offset is, and what removing it loses

- **How many offsets.** At most 13 (this pass's count from the 17 "both" rows): donepezil has a label split;
  agomelatine has one ("a non-saturable and saturable, respectively, binding of approximately 35 % each",
  `configs/drug_plasma_carriers_v5.csv:59`); cocaine is one of "The six conversions made by research passes" that
  "count as sourced members" (draft lines 1014-1016); tiagabine is a zwitterion and "goes to sourcing". That leaves
  bromazepam, fluoxetine, olanzapine, prazosin, risperidone, sertindole, duloxetine, ziprasidone, reboxetine,
  asenapine, perampanel, suvorexant and brexpiprazole.
- **What it can learn from.** By construction the offset exists only for a compound with no measured share, so there
  is no measurement for it to move toward; its only signal is the labels. And it moves one edge weight that sits
  beside an edge gate, which 9.170 calls "parallel to first order" (`docs/open_decisions.md:280`).
- **What it moves.** The two shares of a "both" compound sum to one, so the offset does not change how much of the
  compound is bound, (1 - fu); it only moves bound compound between the albumin edge and the orosomucoid edge. In
  numbers (this pass's arithmetic, share of orosomucoid = 10^y / (1 + 10^y)): y = 0 gives 0.50 and 0.50; y = -0.55,
  donepezil's, gives 0.22 and 0.78; y = -1 gives 0.09 and 0.91; y = +1 gives 0.91 and 0.09. A miss of one log unit
  therefore changes the smaller edge about five-fold and the larger edge by less than two-fold.
- **What the physiology loses without it.** For up to 13 compounds, the apportionment between the two carriers stays
  at the class value and cannot follow the compound. That matters to any prediction that turns on which carrier
  holds the compound, since the two carriers vary differently between people (item 37j's reference ranges, albumin
  "42 to 47 g/L" against orosomucoid "0.4 to 1.2 g/L", `docs/preregistration.md:3420-3425`). It does not change the
  compound's total sequestration.

### 3.4 Recommendation for (c)

**Not learned; the offset is fixed at zero and the class's sourced range is propagated.** A fallback compound takes
its fraction-weighted mix of the class medians, as registered, and the class's range (item 37j's "pair of weighted
quantiles") is carried through the two edge weights as a range instead of serving as the clamp of a learned offset.
A class with fewer than three sourced members gives no value and its compounds are listed for sourcing, as 37h and
37j already have it.

- **Why not learned.** There is nothing measured for the offset to stay near; 13 parameters would be asked of labels
  to place a quantity a binding experiment measures; and the earlier pass's own check has the class missing its bar.
- **Why not a point without the range.** Sections 3.2 (2) and (3): within a class, members differ by the sign of y
  and by up to three log units. A point alone would state a split to a precision the class does not have.
- **What it costs the owner.** For up to 13 compounds the split between albumin and orosomucoid is reported as a
  range that may be wide, and for the cationic class it may span both sides of an even split. Total bound compound
  is unaffected. The honest alternative for any of the 13, already registered, is sourcing: reboxetine's label gives
  a direction now.
- **What it leaves owed.** McNamara and Meiman's Table 3 back on disk as a committed, licence-checked list of
  members (values cited, the table not copied, its licence being closed); then the leave-one-out miss by class,
  which is the number this section could not give; and the 9.191 row's own planted check, since a share fixed at the
  wrong end "can be answered only by closing the edge" (`docs/open_decisions.md:301`).

## 4. The three recommendations in one place

| Value | Stand-in | Outputs changed today | Owed before it is built |
| --- | --- | --- | --- |
| (a) charged fraction | not learned; median by the registered rule, the spread propagated | none (mianserin has one carrier) | the seed's 7.75 against 0.55; the constants as a committed file |
| (b) three albumin parameters | not learned; one-sided range 0 to 1 log unit favouring the deprotonated form, centre 0.44 or 0.16, propagated | none (no zwitterion takes a computed share) | Table S1 of Dargó 2020; a second source; which three differences |
| (c) offset per medication | not learned; zero, the class's sourced range propagated | none built; up to 13 compounds' split becomes a range | McNamara Table 3; the miss by class |

## 5. Sources tried, refusals and failures

- **PubChem**, 19 addresses under the pKa host exception: 4 read, 15 HTTP 404. DrugBank lines in two records were
  printed by this pass's first parser before it filtered them; nothing rests on them.
- **McNamara and Meiman 2019**: no PMC id; Consensus blocked; OpenAlex closed. ScienceDirect was not requested; its
  refusal of the reader is already on record in `docs/references.bib`.
- **Al-Qassabi et al. 2024** (doi:10.1016/j.xphs.2024.02.024; Crossref version-of-record entry
  `http://creativecommons.org/licenses/by/4.0/`, start 26 February 2024, saved `crossref/48e170a834e76ea7.txt`,
  SHA-256 48e170a834e76ea775db8e7a55c61b57b5a625192e0fd5ea9802bcfdc32be69a): Consensus's full-text tool answered
  "Full text is temporarily unavailable" three times, which is not a refusal and is to be repeated;
  `jpharmsci.org` is disallowed by its robots file, a refusal. Its Europe PMC abstract (saved under `tan2024/`,
  SHA-256 7a61a57ce746401b86d1278b750ae9ba4775ce642d19dd49eb6f8bae15758585) describes a single-protein model, so it
  was not expected to hold the share table and nothing is taken from it.
- **Smith and Waters 2019** (PMC7089466, already `smith2019pharmacokinetic` in the bibliography): full text read,
  saved `pubmed_fulltext_PMC7089466.txt`, SHA-256
  7463d036f8882a2ae8a7574e6e5af8f9c43ed2eeaf42de47665495afdbdc0ae0; no per-compound share table.
- **"The plasma protein binding of basic drugs."**, Br J Clin Pharmacol 1986 (PMID 3790398, PMC1401182): the connector returned no full text; Crossref answered 429 once for
  its record (transient, not repeated). Not read.
- **Crossref** 429 on one address, as above.
- No page carried text addressed to an AI assistant. Nothing of the owner's went into a request.

## 6. Entries owed in docs/references.bib

Built on Opus, fields from PubMed confirmed against Europe PMC, as `CLAUDE.md` asks; this pass supplies what was
read.

- **Dargó, Bajusz, Simon, Müller, Balogh 2020**, J Med Chem 63(4):1763-1774, PMID 31995375, PMC7307925,
  doi:10.1021/acs.jmedchem.0c00046. Note: full text read on Fable on 27 December 2026 through the PubMed connector
  (text only; equations, figures and Table S1 not held); the source of item 37j's bound on the three albumin
  parameters; Table 2's 31 shifts, their direction for the eight largest, and the conditions (33.3 μM albumin, 1:1,
  0.15 M KCl, 25.0 °C); licence by Crossref's version-of-record entry (ACS AuthorChoice CC BY terms, start
  11 February 2020).
- **"Drug binding in sera deficient in lipoproteins, albumin or orosomucoid." 1983**, Br J Clin Pharmacol, PMID 6626414, PMC1427992,
  doi:10.1111/j.1365-2125.1983.tb02155.x. Note: abstract only; qualitative roles of albumin and orosomucoid by class
  in deficient sera; not open (Crossref holds Wiley's terms for the version of record). Authors, volume and
  pages were not in what this pass read and are to be taken from the PubMed record.
- **`mcnamara2019predicting`** (existing entry): its note, "The table of shares was not retrieved", disagrees with
  the rulings draft's C11; to be corrected once the table is back, with the three closed routes of 27 December 2026
  added.
